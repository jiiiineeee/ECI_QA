import pytest

class TestAuthExpiredToken:
    """1. [403] 토큰 만료 예외 케이스 테스트"""

    def test_expired_token_error(self, api_client):
    
        endpoint = f"{api_client.base_url}/storage/object_storage"
        
        # 기존 정상 토큰 백업
        original_auth = api_client.headers.get("Authorization")

        # 만료된 가짜 토큰
        expired_token = (
            "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9."
            "eyJleHAiOjE1MTYyMzkwMjIsIm5hbWUiOiJKb2huIERvZSIsImlhdCI6MTUxNjIzOTAyMn0."
            "SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c"
        )

        try:
            api_client.headers.update({"Authorization": f"Bearer {expired_token}"})

            response = api_client.get(endpoint)

            # 403 Unauthorized가 오면 성공
            if response.status_code == 403:
                print(f"\n토큰 만료 403 응답 확인")
            elif response.status_code == 200:
                pytest.fail("응답코드: 200")
            else:
                pytest.fail(f"잘못된 응답코드: {response.status_code} (내용: {response.text})")

        finally:
            # 헤더 복구
            api_client.headers.update({"Authorization": original_auth})

class TestBucketException:
    """2. [409] 이미 존재하는 이름으로 버킷 생성 예외 케이스 테스트"""

    def test_bucket_duplicate_name_error(self, api_client, get_next_name):
        endpoint = f"{api_client.base_url}/storage/object_storage"
        
        duplicate_name = get_next_name("dup-bucket-test")
        
        payload = {
            "name": duplicate_name,
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "size_gib": 10,
            "tags": {}
        }

        # 버킷 첫 번째 생성
        first_res = api_client.post(endpoint, json=payload)
        assert first_res.status_code in [200, 201], "사전 버킷 생성 실패"

        # 버킷 두 번째 생성 (중복 이름)
        second_res = api_client.post(endpoint, json=payload)

        assert second_res.status_code == 409
        
        error_data = second_res.json()
        assert error_data.get("code") == "name_already_exists"
        assert error_data.get("message") == "object storage with this name already exists"
    
        # 생성한 버킷 정리
        bucket_id = first_res.json().get("id")
        if bucket_id:
            api_client.delete(f"{endpoint}/{bucket_id}")

class TestUserException:
    """3. [409] 이미 존재하는 이름으로 사용자 생성 예외 케이스 테스트"""

    def test_user_duplicate_name_error(self, api_client, get_next_name):
        endpoint = f"{api_client.base_url}/storage/object_storage/user"
        
        # 첫 번째 사용자 생성
        duplicate_name = get_next_name("dup-user-test")
        payload = {
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "name": duplicate_name,
            "tags": {}
        }
        
        first_res = api_client.post(endpoint, json=payload)
        assert first_res.status_code in [200, 201], "사전 사용자 생성 실패"
        first_user_id = first_res.json().get("id")

        try:
            # 두 번째 생성
            second_res = api_client.post(endpoint, json=payload)

            assert second_res.status_code == 409, f"잘못된 응답코드: {second_res.status_code}"
            
            error_data = second_res.json()
            assert error_data.get("code") == "name_already_exists"
            assert error_data.get("message") == "object storage user with this name already exists"

        finally:
            # 생성했던 사용자 삭제
            if first_user_id:
                api_client.delete(f"{endpoint}/{first_user_id}")

class TestUserGrantException:
    """4. [409] 버킷이 비활성 상태일 때 사용자 권한 생성 예외 케이스 테스트"""
    def test_grant_user_error(self, api_client, ready_resource_set):  

        grant_endpoint = f"{api_client.base_url}/storage/object_storage/user_grant"

        res = ready_resource_set
        bucket_id = res['bucket_id']
        user_id = res['user_id']

        # 사용자를 삭제하여 비활성 상태 유도
        user_endpoint = f"{api_client.base_url}/storage/object_storage/user/{user_id}"
        api_client.delete(user_endpoint)

        # 권한 생성 시도
        payload = {
            "object_storage_id": bucket_id,
            "object_storage_user_id": user_id,
            "permission": "read_write",
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"
        }
        response = api_client.post(grant_endpoint, json=payload)

        assert response.status_code == 409
        error_data = response.json()
        assert error_data.get("code") == "object_storage_user_unexpected_status"
        
        # 에러 메시지에 'activated'여야 한다는 내용이 있는지 확인
        assert "activated" in error_data.get("message", "").lower()

        # 실제 상태값이 비활성인지 확인
        detail_status = error_data.get("detail", {}).get("object_storage_user", {}).get("status")
        assert detail_status in ["deleted", "deleting"], f"상세 정보의 상태값이 비활성 상태가 아님: {detail_status}"

class TestBucketValidationError:
    """5. [422] 버킷 생성 시 허용 데이터 범위 미달 예외 테스트"""

    def test_bucket_size_error(self, api_client, get_next_name):
        endpoint = f"{api_client.base_url}/storage/object_storage"
        new_name = get_next_name("min-size-test")
        
        # size_gib를 허용 범위(1 이상) 미만인 0으로 설정
        payload = {
            "name": new_name,
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "size_gib": 0,
            "tags": {}
        }

        response = api_client.post(endpoint, json=payload)

        assert response.status_code == 422, f"잘못된 응답코드: {response.status_code}"

        # 에러 코드 분류 확인
        error_data = response.json()
        assert error_data.get("code") == "invalid_parameters"

class TestUserValidationError:
    """6. [422] 공백 이름으로 사용자 생성 시 에러 테스트"""

    def test_user_empty_name_error(self, api_client):   
        endpoint = f"{api_client.base_url}/storage/object_storage/user"
        
        payload = {
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "name": "",
            "tags": {}
        }

        response = api_client.post(endpoint, json=payload)

        assert response.status_code == 422, f"잘못된 응답코드: {response.status_code}"
        assert response.json().get("code") == "invalid_parameters"

class TestUserGrantValidationError:
    """7. [422] 권한 수정 시 잘못된 권한 값 입력 예외 테스트"""

    def test_patch_grant_permission_error(self, api_client, ready_resource_set):

        grant_endpoint = f"{api_client.base_url}/storage/object_storage/user_grant"
        
        # 정상적인 권한을 먼저 생성
        res = ready_resource_set
        setup_payload = {
            "object_storage_id": res['bucket_id'],
            "object_storage_user_id": res['user_id'],
            "permission": "read_write",
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"
        }
        setup_res = api_client.post(grant_endpoint, json=setup_payload)
        grant_id = setup_res.json().get('id')

        # 오타가 섞인 잘못된 값 "read_onl"으로 PATCH 요청
        patch_url = f"{grant_endpoint}/{grant_id}"
        patch_payload = {"permission": "read_onl"}
        
        response = api_client.patch(patch_url, json=patch_payload)

        assert response.status_code == 422, f"잘못된 응답코드: {response.status_code}"
        
        error_data = response.json()
        assert error_data.get("code") == "invalid_parameters"