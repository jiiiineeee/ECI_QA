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

@pytest.fixture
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

@pytest.fixture
def block_storage(api_client): #블록 스토리지 생성 후 id 반환
    payload = {
        "name": "disk-t1",
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "size_gib": 10,
        "dr": False,
        "image_id": None,
        "snapshot_id": None
    }
    response = api_client.post(f"{api_client.base_url}/storage/block_storage",
    json=payload)        
    response.raise_for_status()
    storage_id = response.json()["id"]

    yield storage_id
      
    api_client.delete( # 종료할 때 생성한 블록 스토리지 delete
        f"{api_client.base_url}/storage/block_storage/{storage_id}"
    )
       
@pytest.fixture 
def block_storage_for_delete(api_client): #삭제된거 다시 delete 리퀘스트 보내면 문제 있을수도 있어서 삭제 전용으로 생성
    payload = {
        "name": "disk-t1",
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "size_gib": 10,
        "dr": False,            
        "image_id": None,
        "snapshot_id": None
    }        
    response = api_client.post(f"{api_client.base_url}/storage/block_storage",
    json=payload)
    response.raise_for_status()
    storage_id = response.json()["id"]

    yield storage_id
