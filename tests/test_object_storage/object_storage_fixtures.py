import pytest
import random
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome import options
from pages.login_page import LoginPage
from pages.main_page import MainPage
from config.config import Config
from data.object_payload import get_bucket_create_payload, get_bucket_update_payload
from data.object_payload import get_user_create_payload, get_user_patch_payload

@pytest.fixture
def get_next_name():
    def _generate(target_type="bucket"):
        random_num = random.randint(1000, 9999)
        
        if target_type == "user":
            prefix = "Team1-user"
        else:
            prefix = "Team1-bucket"
            
        return f"{prefix}{random_num}"

    return _generate

@pytest.fixture
def team1_bucket_manager(api_client, get_next_name):
    created_ids = []

    def _get_or_create_bucket():
        endpoint = f"{api_client.base_url}/storage/object_storage"
        
        while True:
            target_name = get_next_name(target_type="bucket") 
            payload = get_bucket_create_payload(target_name)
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
    created_ids = []

    def _get_or_create_user():
        endpoint = f"{api_client.base_url}/storage/object_storage/user"
        
        for _ in range(3):
            target_name = get_next_name(target_type="user") 
            payload = get_user_create_payload(target_name)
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
    bucket = team1_bucket_manager()
    user = team1_user_manager()
    
    # 자동 삭제 해제
    if 'remove_from_manager' in bucket: bucket['remove_from_manager']()
    if 'remove_from_manager' in user: user['remove_from_manager']()
    
    bucket_endpoint = f"{api_client.base_url}/storage/object_storage"
    user_endpoint = f"{api_client.base_url}/storage/object_storage/user"
    
    # 활성화 대기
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
def grant_cleanup_manager(api_client):
    to_cleanup = {
        "grant_ids": [],
        "user_ids": [],
        "bucket_ids": []
    }

    yield to_cleanup

    for g_id in to_cleanup["grant_ids"]:
        url = f"{api_client.base_url}/storage/object_storage/user_grant/{g_id}"
        api_client.delete(url)
        for _ in range(100):
            if api_client.get(url).status_code == 404:
                break

    for u_id in to_cleanup["user_ids"]:
        user_url = f"{api_client.base_url}/storage/object_storage/user/{u_id}"
        for _ in range(100):
            res = api_client.delete(user_url)
            if res.status_code in [200, 204, 404]:
                break

    for b_id in to_cleanup["bucket_ids"]:
        bucket_url = f"{api_client.base_url}/storage/object_storage/{b_id}"
        for _ in range(100):
            res = api_client.delete(bucket_url)
            if res.status_code in [200, 204, 404]:
                break
