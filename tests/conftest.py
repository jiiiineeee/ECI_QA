import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome import options
from pages.login_page import LoginPage
from pages.main_page import MainPage
from config.config import Config
import requests
import re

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
def team1_bucket_manager(api_client):
    """'Team1-bucketXX'(XX는 숫자) 패턴의 버킷을 찾아 재사용하거나 없으면 생성"""
    created_ids = []

    def _get_or_create_bucket():
        endpoint = f"{api_client.base_url}/storage/object_storage"
        
        # 전체 버킷 목록 조회
        list_res = api_client.get(endpoint)
        all_buckets = list_res.json() if list_res.status_code == 200 else []

        # 'Team1-bucket' + '숫자' 패턴 찾기
        found_buckets = []
        for b in all_buckets:
            name = b.get('name', '')
            if re.search(r'Team1-bucket\d+', name, re.IGNORECASE):
                found_buckets.append(b)

        # 기존 버킷이 있으면 마지막 항목 재사용
        if found_buckets:
            target_bucket = found_buckets[-1]
            #print(f"\n목록에서 버킷 발견: {target_bucket.get('name')}")
            return target_bucket

        # 없으면 Team1-bucket01로 새로 생성
        target_name = "Team1-bucket01"
        #print(f"\n버킷이 없음 새로 생성: {target_name}")
        
        payload = {
            "name": target_name,
            "size_gib": 10,
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"
        }
        create_res = api_client.post(endpoint, json=payload)
        
        if create_res.status_code not in [200, 201]:
            pytest.fail(f"버킷 생성 실패: {create_res.text}")
            
        new_data = create_res.json()
        created_ids.append(new_data['id'])
        return new_data

    yield _get_or_create_bucket

    # 테스트 과정에서 생성한 버킷만 삭제
    for b_id in created_ids:
        api_client.delete(f"{api_client.base_url}/storage/object_storage/{b_id}")

@pytest.fixture
def get_next_name(api_client):
    """지정된 타입(bucket/user)의 다음 번호 이름을 생성하는 헬퍼"""
    def _generate(target_type="bucket"):
        if target_type == "user":
            endpoint = f"{api_client.base_url}/storage/object_storage/user"
            prefix = "Team1-user"
        else:
            endpoint = f"{api_client.base_url}/storage/object_storage"
            prefix = "Team1-bucket"

        # 목록 조회
        res = api_client.get(endpoint)
        items = res.json() if res.status_code == 200 else []

        # 숫자 추출 및 최대값 찾기
        max_num = 0
        pattern = re.compile(rf"{prefix}(\d+)")
        
        for item in items:
            name = item.get('name', '')
            match = pattern.search(name)
            if match:
                max_num = max(max_num, int(match.group(1)))

        # 다음 이름 반환
        return f"{prefix}{max_num + 1:02d}"

    return _generate