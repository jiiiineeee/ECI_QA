import os
import time
import random
import pytest
import requests

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.login_page import LoginPage
from pages.main_page import MainPage
from config.config import Config
from api.network_api import NetworkAPI
from data import network_payloads
from utils import locator


# =============================
# Browser / UI
# =============================
@pytest.fixture(scope="session")
def browser():
    chrome_options = Options()
    is_ci_mode = os.environ.get("CI_MODE") == "true"

    chrome_options.page_load_strategy = "normal"

    if is_ci_mode:
        print("CI환경에서 테스트 실행")
        chrome_options.add_argument("--headless=new")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument("--disable-site-isolation-trials")

    driver = webdriver.Chrome(options=chrome_options)
    yield driver
    driver.quit()


@pytest.fixture(scope="session")
def browser_open(browser):
    browser.get(Config.login_url)

    login_page = LoginPage(browser)
    main_page = login_page.login()

    assert main_page.page_load(), "로그인 실패"
    yield browser


# =============================
# Auth / API
# =============================
@pytest.fixture(scope="session")
def auth_token(browser_open):
    """브라우저에서 인증 토큰 추출"""
    main_page = MainPage(browser_open)
    token = main_page.get_auth_token()

    if not token or token == "None":
        pytest.fail("브라우저에서 토큰을 가져오지 못했습니다.")

    return token


@pytest.fixture(scope="session")
def api_client(auth_token):
    session = requests.Session()
    session.headers.update({
        "Authorization": f"Bearer {auth_token}",
        "Content-Type": "application/json",
        "Accept": "*/*",
    })
    session.base_url = Config.test_url1
    return session


@pytest.fixture
def network_api(api_client):
    return NetworkAPI(api_client)


# =============================
# Shared State
# =============================
@pytest.fixture(scope="session")
def session_state():
    """네트워크 테스트 간 상태 공유"""
    return {}


# =============================
# Network Payload Base
# =============================
@pytest.fixture(scope="session")
def nic_base_payload():
    return network_payloads.network_nic_payload()


# =============================
# Virtual Network
# =============================
@pytest.fixture
def create_vn_uuid(network_api, request, nic_base_payload):
    endpoint = "virtual_network"
    name = getattr(request.node.instance, "test_name", f"team1-vn-{random.randint(1000,9999)}")

    payload = {
        **nic_base_payload,
        "name": name,
    }

    res = network_api.post_network_api(endpoint, **payload)
    assert res.status_code in (200, 201), f"VN 생성 실패: {res.text}"

    vn_id = res.json()["id"]
    yield {"id": vn_id, "name": name}

    network_api.delete_network_api(endpoint, vn_id)


# =============================
# Subnet
# =============================
@pytest.fixture
def create_subnet_uuid(network_api, create_vn_uuid, request, nic_base_payload):
    endpoint = "subnet"
    vn_id = create_vn_uuid["id"]
    name = getattr(request.node.instance, "test_name", f"team1-sub-{random.randint(10,250)}")

    payload = {
        **nic_base_payload,
        "name": name,
        "attached_network_id": vn_id,
        "network_cidr": "192.168.1.0/24",
        "network_gw": "192.168.1.1",
    }

    res = network_api.post_network_api(endpoint, **payload)
    assert res.status_code in (200, 201), f"Subnet 생성 실패: {res.text}"

    subnet_id = res.json()["id"]
    yield {"id": subnet_id, "name": name}

    network_api.delete_network_api(endpoint, subnet_id)


# =============================
# Network Interface
# =============================
@pytest.fixture
def create_nic_uuid(network_api, create_subnet_uuid, request, nic_base_payload):
    endpoint = "network_interface"
    subnet_id = create_subnet_uuid["id"]
    name = getattr(request.node.instance, "test_name", f"team1-nic-{random.randint(1000,9999)}")

    payload = {
        **nic_base_payload,
        "name": name,
        "attached_subnet_id": subnet_id,
    }

    res = network_api.post_network_api(endpoint, **payload)
    assert res.status_code in (200, 201), f"NIC 생성 실패: {res.text}"

    nic_id = res.json()["id"]
    yield {"id": nic_id, "name": name}

    network_api.delete_network_api(endpoint, nic_id)


# =============================
# UI E2E Network Navigation
# =============================
@pytest.fixture
def network_E2E_set(browser_open):
    mp = MainPage(browser_open)

    network_btn = mp.wait_presence(locator.NETWORK_ICON_BTN)
    network_btn.click()

    yield browser_open

    btn = mp.wait_visibility_element(locator.ELICE_BTN)
    btn.click()
    network_btn.click()


# =============================
# Generic Cleanup Helper
# =============================
@pytest.fixture
def network_E2E_cleanup(network_api):
    def _cleanup(endpoint, name):
        uuid = network_api.get_uuid_name(endpoint, name)
        if uuid:
            network_api.delete_network_api(endpoint, uuid)
    yield _cleanup
