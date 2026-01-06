import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.options import Options
from pages.login_page import LoginPage
from pages.main_page import MainPage
from config.config import Config
import requests
from utils import locator
import os
from dotenv import load_dotenv
import random
import allure
import subprocess
import os
import pytest
import datetime
import csv
import math
from utils.logger import Log

IS_CI = os.getenv("CI", "false").lower() == "true"
test_results = {}

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    
    # 로거용 결과 기록 (passed, failed 등을 저장)
    if rep.failed:
        test_results[item.nodeid] = "failed"
    elif rep.when == "call":
        test_results[item.nodeid] = rep.outcome

    # 얼루어용 실패 시 스크린샷 캡처
    if rep.failed:
        try:
            if "browser" in item.funcargs:
                driver = item.funcargs["browser"]
                allure.attach(
                    driver.get_screenshot_as_png(),
                    name=f"fail_screenshot_{rep.when}",
                    attachment_type=allure.attachment_type.PNG
                )
        except Exception as e:
            Log.d(f"스크린샷 촬영 실패: {e}")

@pytest.fixture(scope="session")
def jmeter_runner(auth_token):
    def _run(test_name, user_count, rampup, duration, jmx_name="network_interface.jmx"):
        root_dir = os.getcwd()

        if os.getenv("CI", "false").lower() == "true":
            # CI 환경: Dockerfile 경로
            jmeter_bin = "/opt/jmeter/bin/jmeter"
        else:
            # 로컬 환경: .env 파일의 LOCAL_JMETER_PATH 우선, 없으면 기본 명령어 호출
            jmeter_bin = os.getenv("LOCAL_JMETER_PATH", "jmeter")
        
        if jmeter_bin != "jmeter" and not os.path.exists(jmeter_bin):
            pytest.fail(f"JMeter를 찾을 수 없습니다. 경로를 확인하세요: {jmeter_bin}")
        
        # --- 테스트 실행 로직 시작 ---
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        run_id = f"{test_name}_u{user_count}_{timestamp}"
        
        base_report_dir = os.path.join(root_dir, "reports")
        result_jtl = os.path.join(base_report_dir, f"{run_id}.jtl")
        report_dir = os.path.join(base_report_dir, run_id)
        
        os.makedirs(report_dir, exist_ok=True)
        jmx_path = os.path.join(root_dir, "data", jmx_name)

        command = [
            jmeter_bin, "-n",
            "-t", jmx_path,
            "-l", result_jtl,
            "-e", "-o", report_dir,
            f"-Jtoken={auth_token}",
            f"-Juser={user_count}",
            f"-Jrampup={rampup}",
            f"-Jduration={duration}",
            "-Jloops=-1"
        ]

        print(f"\n[PERF] Running: {test_name} with {user_count} users")
        process = subprocess.run(command, capture_output=True, text=True)

        if process.returncode != 0:
            pytest.fail(f"JMeter 실행 실패: {process.stderr}")

        # 결과 데이터 파싱 및 통계 계산
        elapsed_times = []
        errors = 0
        with open(result_jtl, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    elapsed_times.append(int(row['elapsed']))
                    if row['success'].lower() == 'false':
                        errors += 1
                except (KeyError, ValueError, TypeError):
                    continue
        
        total_samples = len(elapsed_times)
        if total_samples == 0: 
            return {"p95": 0, "err": 0, "max": 0, "count": 0, "dir": report_dir}

        elapsed_times.sort()
        p95_idx = max(0, math.ceil(total_samples * 0.95) - 1)
        
        return {
            "p95": elapsed_times[p95_idx],
            "err": (errors / total_samples) * 100,
            "max": elapsed_times[-1],
            "count": total_samples,
            "dir": report_dir
        }
    return _run

@pytest.fixture(scope="session")
def browser():
    chrome_options = Options()
    is_ci_mode = os.environ.get("CI_MODE") == "true"
    if is_ci_mode:
        print("CI환경에서 테스트 실행")
        chrome_options.page_load_strategy = 'normal'
        chrome_options.add_argument("--headless=new") 
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument("--disable-site-isolation-trials")
        chrome_options.add_argument('--lang=ko-KR')
  
        chrome_options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36')
        prefs = {"intl.accept_languages": "ko,ko-KR",}
        chrome_options.add_experimental_option("prefs", prefs)
    else:
        chrome_options.page_load_strategy = 'normal'

    driver = webdriver.Chrome(options=chrome_options)
    yield driver
    driver.quit()

@pytest.fixture(scope="session")
def browser_open(browser):
    browser.get(Config.TEST_URL)
    wait = WebDriverWait(browser, 40)
    
    try:
        wait.until(lambda d: d.find_elements(*locator.USERNAME_INPUT) or d.find_elements(*locator.PROFILE_BTN))
        
        if browser.find_elements(*locator.USERNAME_INPUT):
            print("[DEBUG] 로그인 진행")
            login_page = LoginPage(browser)
            main_page_instance = login_page.login()
        else:
            print("[DEBUG] 세션 유지됨 - 바로 메인으로")
            main_page_instance = MainPage(browser)

        assert main_page_instance.page_load(), "메인 페이지 로드 실패"
        
    except Exception as e:
        pytest.fail(f"환경 준비 중 오류 발생: {e}")
    
    yield browser

@pytest.fixture(scope="session")
def auth_token(browser_open):
    """MainPage로부터 토큰을 직접 전달받음"""
    main_page = MainPage(browser_open)
    
    # 파일을 거치지 않고 바로 변수에 담기
    token = main_page.get_auth_token()
    
    if not token or token == "None":
        pytest.fail("브라우저에서 토큰을 가져오지 못했습니다.")
        
    return token

@pytest.fixture
def api_client(auth_token):
    """추출된 토큰 파라미터를 UserAPI에 바로 전달"""
    # 세션 객체 생성 시 토큰 바로 주입
    session = requests.Session()
    session.headers.update({
        "Authorization": f"Bearer {auth_token}",
        "Content-Type": "application/json",
        "Accept": "*/*"
    })
    session.BASE_URL = f"{Config.API_URL}"
    return session

@pytest.fixture(autouse=True)
def auto_log_setup(request):
    module_name = request.module.__name__.split(".")[-1]
    function_name = request.node.name
    root_dir = request.config.rootdir
    
    Log.setup(module_name, root_dir)
    Log.i(f"▶️ [{function_name}] 테스트 시작")
    
    yield

    result = test_results.get(request.node.nodeid, "UNKNOWN")
    
    if result == "passed":
        Log.i(f"✅ [{function_name}] 결과: PASSED")
    elif result == "failed":
        Log.i(f"❌ [{function_name}] 결과: FAILED")
    else:
        Log.i(f"⚠️ [{function_name}] 결과: {result.upper()}")

    Log.i(f"◀️ [{function_name}] 테스트 종료")