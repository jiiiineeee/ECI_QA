import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome import options
from pages.login_page import LoginPage
from pages.main_page import MainPage
from config.config import Config
import requests
import os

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
    """MainPage를 이용해 토큰을 추출하고, 그 값을 반환"""
    main_page = MainPage(browser_open)
    
    main_page.get_auth_token() 
    
    # 저장된 파일에서 토큰 값만 읽어서 반환
    token_file = os.path.join('data', 'accessTokenValue.txt')
    with open(token_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        token = lines[1].strip() if len(lines) > 1 else ""
    
    return token

@pytest.fixture
def api_client(auth_token):
    """기본 URL과 인증 헤더가 세팅된 세션 객체 반환"""
    session = requests.Session()
    # 공통 헤더 설정
    session.headers.update({
        "Authorization": f"Bearer {auth_token}",
        "Content-Type": "application/json"
    })
    # 공통 URL 저장
    session.base_url = "https://portal.gov.elice.cloud/api/user/resource/storage/object_storage"
    return session