import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.options import Options
from pages.login_page import LoginPage
from pages.main_page import MainPage
from config.config import Config
import requests
from api.network_api import NetworkAPI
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

IS_CI = os.getenv("CI", "false").lower() == "true"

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
    else:
        # 로컬 전체화면
        chrome_options.page_load_strategy = 'normal'

    driver = webdriver.Chrome(options=chrome_options)
    yield driver
    driver.quit()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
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
            print(f"스크린샷 촬영 실패: {e}")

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

@pytest.fixture
def network_api(api_client):
    return NetworkAPI(api_client)


@pytest.fixture(scope="session")
def session_state():
    """API 테스트 간 공유 상태 (ex. PUBLIC_IP_ID)"""

    return {}

@pytest.fixture
def get_next_name():
    """랜덤한 숫자를 붙여 이름 생성"""
    def _generate(target_type="bucket"):
        # 4자리 랜덤 숫자 생성
        random_num = random.randint(1000, 9999)
        
        if target_type == "user":
            prefix = "Team1-user"
        else:
            prefix = "Team1-bucket"
            
        return f"{prefix}{random_num}"

    return _generate

@pytest.fixture
def team1_bucket_manager(api_client, get_next_name):
    """버킷을 생성하고 자동 삭제"""
    created_ids = []

    def _get_or_create_bucket():
        endpoint = f"{api_client.BASE_URL}/storage/object_storage"
        
        while True:
            target_name = get_next_name(target_type="bucket") 
            
            payload = {
                "name": target_name,
                "size_gib": 10,
                "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"
            }
            
            create_res = api_client.post(endpoint, json=payload)
            
            if create_res.status_code == 409:
                continue
                
            if create_res.status_code in [200, 201]:
                new_data = create_res.json()
                new_data['name'] = target_name 
                b_id = new_data['id']
                created_ids.append(b_id)
                
                new_data['remove_from_manager'] = lambda: created_ids.remove(b_id) if b_id in created_ids else None
                return new_data
            else:
                pytest.fail(f"버킷 생성 실패: {create_res.text}")

    yield _get_or_create_bucket

    for b_id in created_ids:
        api_client.delete(f"{api_client.BASE_URL}/storage/object_storage/{b_id}")

@pytest.fixture
def team1_user_manager(api_client, get_next_name):
    """사용자를 생성하고 테스트 종료 후 자동 삭제"""
    created_ids = []

    def _get_or_create_user():
        endpoint = f"{api_client.BASE_URL}/storage/object_storage/user"
        
        for _ in range(3):
            target_name = get_next_name(target_type="user") 
            
            payload = {
                "name": target_name,
                "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
                "tags": {}
            }
            
            res = api_client.post(endpoint, json=payload)
            
            if res.status_code == 409:
                continue
                
            if res.status_code in [200, 201]:
                data = res.json()
                data['name'] = target_name 
                u_id = data['id']
                created_ids.append(u_id)
                
                data['remove_from_manager'] = lambda: created_ids.remove(u_id) if u_id in created_ids else None
                return data
            else:
                pytest.fail(f"사용자 생성 실패: {res.text}")
        
        pytest.fail("최대 재시도 횟수 초과로 사용자 생성 실패")

    yield _get_or_create_user

    # 테스트 종료 후 자동 삭제
    for u_id in created_ids:
        api_client.delete(f"{api_client.BASE_URL}/storage/object_storage/user/{u_id}")

@pytest.fixture
def ready_resource_set(api_client, team1_bucket_manager, team1_user_manager):
    """버킷과 유저를 생성하고 'activated' 상태까지 대기 후 정보를 반환"""
    bucket = team1_bucket_manager()
    user = team1_user_manager()
    
    # 자동 삭제 해제
    if 'remove_from_manager' in bucket: bucket['remove_from_manager']()
    if 'remove_from_manager' in user: user['remove_from_manager']()
    
    bucket_endpoint = f"{api_client.BASE_URL}/storage/object_storage"
    user_endpoint = f"{api_client.BASE_URL}/storage/object_storage/user"
    
    # 활성화 대기 로직
    is_ready = False
    for _ in range(100):
        b_res = api_client.get(f"{bucket_endpoint}/{bucket['id']}")
        u_res = api_client.get(f"{user_endpoint}/{user['id']}")
        
        if (b_res.status_code == 200 and b_res.json().get('status') == 'activated' and 
            u_res.status_code == 200 and u_res.json().get('status') == 'activated'):
            is_ready = True
            break
        
    if not is_ready:
        pytest.fail(f"리소스({user['name']}, {bucket['name']}) 활성화 대기 타임아웃")
        
    return {
        "bucket": bucket,
        "user": user,
        "bucket_id": bucket['id'],
        "user_id": user['id'],
        "user_name": user['name'],
        "bucket_name": bucket['name']
    }


