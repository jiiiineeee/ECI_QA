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
    browser.get(Config.test_url)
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
        "Content-Type": "application/json",
        "Accept": "*/*"
    })

    return session

@pytest.fixture(scope="session")
def session_state():
    """API 테스트 간 공유 상태 (ex. PUBLIC_IP_ID)"""

    return {}

@pytest.fixture
def expired_api_client():
    session = requests.Session()
    session.headers.update({
        "Authorization": "Bearer expired.token.value",
        "Content-Type": "application/json",
    })
    return session

@pytest.fixture
def attached_public_ip_id():
    ip_id = os.getenv("ATTACHED_PUBLIC_IP_ID")
    assert ip_id, "ATTACHED_PUBLIC_IP_ID 환경변수 필요"
    return ip_id
