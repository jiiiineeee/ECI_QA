import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome import options
from pages.login_page import LoginPage
from pages.main_page import MainPage
from config.config import Config
import requests
from api.network_api import NetworkAPI
import re
import json
import os
from dotenv import load_dotenv
import random

@pytest.fixture(scope="session")
def browser():
    driver = webdriver.Chrome()

    yield driver
    driver.quit()

@pytest.fixture(scope="session")
def browser_open(browser):
    browser.get(Config.TEST_URL)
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
    session.BASE_URL = f"{Config.API_URL}"
    return session

@pytest.fixture
def network_api(api_client):
    return NetworkAPI(api_client)

@pytest.fixture
def create_nic_uuid(network_api, create_subnet_uuid):
    if not create_subnet_uuid:
        return None
    
    endpoint = "network_interface"
    nic_id = None
    unique_name = f"team1-nic-test-"
    payload = {
        "name": unique_name,
        "attached_subnet_id": create_subnet_uuid
    }
    
    response = network_api.post_network_api(endpoint, **payload)
 
    if response.status_code in [200, 201]:
        nic_id = response.json().get("id")
        print(f"\nNIC ID: {nic_id}")
    else:
        print(f"\n상태코드: {response.status_code}, 사유: {response.text}")

    yield nic_id

    if nic_id:
        network_api.delete_network_api(endpoint, nic_id)
        print(f"\n네트워크 인터페이스 삭제됨: {nic_id}")

@pytest.fixture
def create_subnet_uuid(network_api, create_vn_uuid):
    if not create_vn_uuid:
        return None

    endpoint = "subnet"
    rand = random.randint(1, 254)
    payload = {
        "name": f"team1-sub-{rand}",
        "attached_network_id": create_vn_uuid,
        "network_cidr": f"192.168.0.0/16",
        "network_gw": f"192.168.0.1/24"
    }
    
    response = network_api.post_network_api(endpoint, **payload)
    subnet_id = response.json().get("id") if response.status_code in [200, 201] else None

    yield subnet_id 

    if subnet_id:
        network_api.delete_network_api(endpoint, subnet_id)

@pytest.fixture
def create_vn_uuid(network_api):
    endpoint = "virtual_network"
    vn_id = None
    unique_name = f"team1-vn-test-"
    payload = {
        "name": unique_name,
        "network_cidr": "192.168.0.0/16" 
    }
    
    response = network_api.post_network_api(endpoint, **payload)
 
    if response.status_code in [200, 201]:
        vn_id = response.json().get("id")
        print(f"\n가상 네트워크 ID: {vn_id}")
    else:
        print(f"\n상태코드: {response.status_code}, 사유: {response.text}")

    yield vn_id 

    if vn_id:
        network_api.delete_network_api(endpoint, vn_id)
        print(f"\n가상 네트워크 삭제됨: {vn_id}")

@pytest.fixture(scope="session")
def session_state():
    """API 테스트 간 공유 상태 (ex. PUBLIC_IP_ID)"""

    return {}
