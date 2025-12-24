import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome import options
from pages.login_page import LoginPage
from pages.main_page import MainPage
from config.config import Config
import requests
import os
from dotenv import load_dotenv

@pytest.fixture(scope="session")
def browser():
    driver = webdriver.Chrome()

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

@pytest.fixture(scope="session")
def api_client(auth_token):
    """추출된 토큰 파라미터를 UserAPI에 바로 전달"""
    # 세션 객체 생성 시 토큰 바로 주입
    session = requests.Session()
    session.headers.update({
        "Authorization": f"Bearer {auth_token}",
        "Content-Type": "application/json"
    })
    session.base_url = "https://portal.gov.elice.cloud/api/user/resource"
    return session

@pytest.fixture(scope="session")
def created_vm(api_client):
    """
    테스트 세션 전체에서 1개의 VM만 생성
    PATCH/DELETE 테스트에서 재사용
    """
    payload = {
            "name":"team1-vm",
            "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "instance_type_id":"61d9beec-27d5-44df-a3b2-5ec200d2eebb",
            "always_on":False,
            "dr":False,
            "username":"elice",
            "password":"VMcreateteam1",
            "on_init_script":""
    }
    response = api_client.post(f"{api_client.base_url}/compute/virtual_machine", json=payload)
    
    if response.status_code not in [200, 201]:
        pytest.fail(f"VM 생성 실패: {response.status_code}, {response.text}")
    
    vm_id = response.json()["id"]
    yield vm_id  # PATCH/DELETE 테스트에서 사용
    # 테스트 세션 종료 시 VM 삭제
    try:
        api_client.delete(f"{api_client.base_url}/compute/virtual_machine/{vm_id}")
    except Exception as e:
        print(f"이미 삭제된 VM: {e}")

@pytest.fixture(scope="session")
def created_vc(api_client):
    """
    테스트 세션 전체에서 1개의 VC만 생성
    PATCH/DELETE 테스트에서 재사용
    """
    payload = {
        "name":"team1-vc",
        "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "instance_type_id":"ebd06725-a089-4cf8-a0d1-cc7f50b94d17"
        }
    response = api_client.post(f"{api_client.base_url}/compute/virtual_cluster", json=payload)
    
    if response.status_code not in [200, 201]:
        pytest.fail(f"VC 생성 실패: {response.status_code}, {response.text}")
    
    vc_id = response.json()["id"]
    yield vc_id  # PATCH/DELETE 테스트에서 사용
    # 테스트 세션 종료 시 VM 삭제
    try:
        api_client.delete(f"{api_client.base_url}/compute/virtual_cluster/{vc_id}")
    except Exception as e:
        print(f"이미 삭제된 VM: {e}")