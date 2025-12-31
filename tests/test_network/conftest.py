import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from pages.login_page import LoginPage
from pages.main_page import MainPage
from config.config import Config
import requests
from api.network_api import NetworkAPI
from dotenv import load_dotenv
import random
from data import network_payloads
import os
from utils import locator
import time

nic_base_payload = network_payloads.network_nic_payload()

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

@pytest.fixture(scope="session")
def browser_open(browser):
    browser.get(Config.login_url)
    login_page = LoginPage(browser)

    main_page_instance = login_page.login()
    
    assert main_page_instance.page_load(), "로그인 실패"
    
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
    session.base_url = f"{Config.test_url1}"
    return session

@pytest.fixture
def network_api(api_client):
    return NetworkAPI(api_client)

@pytest.fixture
def create_nic_uuid(network_api, create_subnet_uuid, request):
    subnet_id = create_subnet_uuid["id"] if isinstance(create_subnet_uuid, dict) else create_subnet_uuid
    
    if not subnet_id:
        return None
    
    endpoint = "network_interface"
    target_name = request.param if hasattr(request, "param") else getattr(request.node.instance, "test_name", "team1-test-data")

    payload = {**nic_base_payload, "name": target_name, "attached_subnet_id": subnet_id}
    
    response = network_api.post_network_api(endpoint, **payload)
    nic_id = response.json().get("id") if response.status_code in [200, 201] else None

    yield {"id": nic_id, "name": target_name}

    if nic_id:
        network_api.delete_network_api(endpoint, nic_id)
        print(f"\n네트워크 인터페이스 삭제됨: {nic_id}")

@pytest.fixture
def create_subnet_uuid(network_api, create_vn_uuid, request):
    vn_id = create_vn_uuid["id"] if isinstance(create_vn_uuid, dict) else create_vn_uuid
    
    if not vn_id:
        return None

    endpoint = "subnet"
    target_name = request.param if hasattr(request, "param") else getattr(request.node.instance, "test_name", "team1-test-data")

    payload = {**nic_base_payload, "name": target_name, "attached_network_id": vn_id}
    
    response = network_api.post_network_api(endpoint, **payload)
    subnet_id = response.json().get("id") if response.status_code in [200, 201] else None

    yield {"id": subnet_id, "name": target_name}

    if subnet_id:
        network_api.delete_network_api(endpoint, subnet_id)

@pytest.fixture
def create_vn_uuid(network_api, request):
    endpoint = "virtual_network"
  
    target_name = request.param if hasattr(request, "param") else getattr(request.node.instance, "test_name", "team1-test-data")

    payload = {**nic_base_payload, "name": target_name}
    response = network_api.post_network_api(endpoint, **payload)
    vn_id = response.json().get("id") if response.status_code in [200, 201] else None
    yield {"id": vn_id, "name": target_name}

    if vn_id:
        network_api.delete_network_api(endpoint, vn_id)

@pytest.fixture
def network_E2E_set(browser_open):
    mp = MainPage(browser_open)
    network_btn = mp.wait_presence(locator.NETWORK_ICON_BTN)
    network_btn.click()
    print(f"\n[DEBUG] locator type: {type(locator.ELICE_BTN)}")
    print(f"[DEBUG] locator value: {locator.ELICE_BTN}")
    
    yield browser_open
    
    btn = mp.wait_visibility_element(locator.ELICE_BTN)
    btn.click()
    network_btn.click()

@pytest.fixture
def network_E2E_cleanup(network_api):
    def _do_cleanup(endpoint, testdata):
        uuid = network_api.get_uuid_name(endpoint, testdata)
        if uuid:
            network_api.delete_network_api(endpoint, uuid)
    yield _do_cleanup


    
