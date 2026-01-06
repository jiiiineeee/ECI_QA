import pytest
from data.object_payload import (
    get_bucket_create_payload, 
    get_user_create_payload, 
    get_user_grant_payload
)

class TestBucketException:
    # [409] 이미 존재하는 이름으로 버킷 생성 예외 케이스 테스트
    def test_bucket_duplicate_name_error_409(self, api_client, get_next_name, grant_cleanup_manager):
        endpoint = f"{api_client.base_url}/storage/object_storage"
        duplicate_name = get_next_name("dup-bucket-test")
        payload = get_bucket_create_payload(duplicate_name)
        
        # 버킷 첫 번째 생성
        first_res = api_client.post(endpoint, json=payload)
        assert first_res.status_code in [200, 201]
        
        bucket_id = first_res.json().get("id")
        if bucket_id:
            grant_cleanup_manager["bucket_ids"].append(bucket_id)

        # 버킷 두 번째 생성 (중복 이름)
        second_res = api_client.post(endpoint, json=payload)
        assert second_res.status_code == 409
        
        error_data = second_res.json()
        assert error_data.get("code") == "name_already_exists"

    # [409] 이미 존재하는 이름으로 사용자 생성 예외 케이스 테스트
    def test_user_duplicate_name_error_409(self, api_client, get_next_name, grant_cleanup_manager):
        endpoint = f"{api_client.base_url}/storage/object_storage/user"
        duplicate_name = get_next_name("dup-user-test")
        payload = get_user_create_payload(duplicate_name)
         
        # 첫 번째 사용자 생성
        first_res = api_client.post(endpoint, json=payload)
        assert first_res.status_code in [200, 201]
        
        first_user_id = first_res.json().get("id")
        if first_user_id:
            grant_cleanup_manager["user_ids"].append(first_user_id)

        # 두 번째 생성 (중복 이름)
        second_res = api_client.post(endpoint, json=payload)
        assert second_res.status_code == 409
        assert second_res.json().get("code") == "name_already_exists"

    # [409] 사용자가 삭제 상태(비활성)일 때 권한 생성 예외 테스트
    def test_grant_user_error_409(self, api_client, ready_resource_set, grant_cleanup_manager):  
        grant_endpoint = f"{api_client.base_url}/storage/object_storage/user_grant"
        res = ready_resource_set
        
        grant_cleanup_manager["user_ids"].append(res['user_id'])
        grant_cleanup_manager["bucket_ids"].append(res['bucket_id'])

        user_endpoint = f"{api_client.base_url}/storage/object_storage/user/{res['user_id']}"
        api_client.delete(user_endpoint)

        payload = get_user_grant_payload(res['bucket_id'], res['user_id'])
        response = api_client.post(grant_endpoint, json=payload)

        assert response.status_code == 409
        assert response.json().get("code") == "object_storage_user_unexpected_status"

class TestBucketValidationError:
    # [422] 버킷 생성 시 허용 데이터 범위 미달 예외 테스트
    def test_bucket_size_error_422(self, api_client, get_next_name):
        endpoint = f"{api_client.base_url}/storage/object_storage"
        new_name = get_next_name("min-size-test")
        
        payload = get_bucket_create_payload(new_name, size=0)
        response = api_client.post(endpoint, json=payload)

        assert response.status_code == 422
        assert response.json().get("code") == "invalid_parameters"

    # [422] 권한 수정 시 잘못된 권한 값 입력 예외 테스트
    def test_patch_grant_permission_error_422(self, api_client, ready_resource_set, grant_cleanup_manager):
        grant_endpoint = f"{api_client.base_url}/storage/object_storage/user_grant"
        res = ready_resource_set
        
        grant_cleanup_manager["user_ids"].append(res['user_id'])
        grant_cleanup_manager["bucket_ids"].append(res['bucket_id'])
        
        setup_payload = get_user_grant_payload(res['bucket_id'], res['user_id'])
        setup_res = api_client.post(grant_endpoint, json=setup_payload)
        grant_id = setup_res.json().get('id')
        
        if grant_id:
            grant_cleanup_manager["grant_ids"].append(grant_id)

        patch_url = f"{grant_endpoint}/{grant_id}"
        response = api_client.patch(patch_url, json={"permission": "read_onl"})

        assert response.status_code == 422
        assert response.json().get("code") == "invalid_parameters"
