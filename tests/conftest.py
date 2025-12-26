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
from utils.utils import wait_until_block_storage_available
from utils.utils import wait_until_snapshot_deleted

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
        endpoint = f"{api_client.base_url}/storage/object_storage"
        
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
        api_client.delete(f"{api_client.base_url}/storage/object_storage/{b_id}")

@pytest.fixture
def team1_user_manager(api_client, get_next_name):
    """사용자를 생성하고 테스트 종료 후 자동 삭제"""
    created_ids = []

    def _get_or_create_user():
        endpoint = f"{api_client.base_url}/storage/object_storage/user"
        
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
        api_client.delete(f"{api_client.base_url}/storage/object_storage/user/{u_id}")

@pytest.fixture
def ready_resource_set(api_client, team1_bucket_manager, team1_user_manager):
    """버킷과 유저를 생성하고 'activated' 상태까지 대기 후 정보를 반환"""
    bucket = team1_bucket_manager()
    user = team1_user_manager()
    
    # 자동 삭제 해제
    if 'remove_from_manager' in bucket: bucket['remove_from_manager']()
    if 'remove_from_manager' in user: user['remove_from_manager']()
    
    bucket_endpoint = f"{api_client.base_url}/storage/object_storage"
    user_endpoint = f"{api_client.base_url}/storage/object_storage/user"
    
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
def block_storage_for_delete(api_client): # 삭제된거 다시 delete하면 오류가 발생할 수 있어서 삭제 전용으로 생성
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



@pytest.fixture
def snapshot(api_client, block_storage):
    wait_until_block_storage_available(api_client, block_storage, timeout=30)

    payload = {
        "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "name": "snapshot-t1",
        "block_storage_id": block_storage
    }

    response = api_client.post(f"{api_client.base_url}/storage/block_storage/snapshot", json=payload)
    response.raise_for_status()
    snapshot_id = response.json()["id"]
        

    yield snapshot_id

    api_client.delete(
        f"{api_client.base_url}/storage/block_storage/snapshot/{snapshot_id}"
    )
    wait_until_snapshot_deleted(api_client, snapshot_id, timeout=30) # 스냅샷 삭제 완료 대기 이후 block_storage에서 블록 스토리지 삭제

@pytest.fixture
def snapshot_scheduler(api_client, block_storage):
    wait_until_block_storage_available(api_client, block_storage, timeout=30)

    payload = {
        "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "name": "snapshot-scheduler-t1",
        "block_storage_id": block_storage,
        "cron_expression":"2 4 * * *",
        "max_snapshots":7
    }

    response = api_client.post(f"{api_client.base_url}/storage/block_storage/snapshot_scheduler", json=payload)
    response.raise_for_status()
    snapshot_scheduler_id = response.json()["id"]

    yield snapshot_scheduler_id
        
    api_client.delete(
        f"{api_client.base_url}/storage/block_storage/snapshot_scheduler/{snapshot_scheduler_id}"
    )