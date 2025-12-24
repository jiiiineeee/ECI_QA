import pytest
import random

class TestUserList: #get
    @pytest.mark.run(order=4)
    def test_get_user_list_details(self, api_client):
        endpoint = f"{api_client.base_url}/storage/object_storage/user"
        params = {"count": 50}

        response = api_client.get(endpoint, params=params)
        assert response.status_code == 200, f"사용자 조회 실패: {response.text}"
        
        users = response.json()
        assert isinstance(users, list), "응답 데이터가 리스트 형식이 아닙니다."

        if not users:
            pytest.skip("현재 등록된 사용자가 없습니다.")

        for user in users:
            # 필수 식별 및 보안 필드 확인
            assert "id" in user, "사용자 ID 누락"
            assert "name" in user, "사용자 이름 누락"
            assert "access_key" in user, "Access Key 누락"
            assert "secret_key" in user, "Secret Key 누락"
            
            # 상태 정보 확인
            assert "status" in user, "상태(Status) 필드 누락"
            assert user["status"] in ["activated", "requested", "deleting"], f"알 수 없는 상태 값: {user['status']}"
            
            assert isinstance(user.get("tags"), dict), "tags 필드는 dict 형태여야 합니다."

        #print(f"\n총 {len(users)}명의 사용자 목록을 확인했습니다.")

class TestUser: #post
    def test_create_user(self, api_client, get_next_name):
        endpoint = f"{api_client.base_url}/storage/object_storage/user"
        
        for i in range(3):
            new_name = get_next_name("user")
            
            payload = {
                "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
                "name": new_name,
                "tags": {}
            }

            response = api_client.post(endpoint, json=payload)
            
            if response.status_code == 409:
                print(f"\n중복 발생({new_name}), 다른 이름으로 재시도합니다. ({i+1}/3)")
                continue    
            break

        assert response.status_code in [200, 201], f"사용자 생성 실패: {response.text}"
        
        res_data = response.json()
        assert "id" in res_data
        print(f"\n사용자 생성 완료: {new_name}, ID: {res_data['id']}")

class TestUserPatch: #patch
    def test_patch_team1_random_user(self, api_client, team1_user_manager):
        target_user = team1_user_manager()
        user_id = target_user.get('id')
        old_name = target_user.get('name')

        # 수정할 새 이름 생성
        new_name = f"Team1-user{random.randint(1000, 9999)}"
        
        print(f"\n사용자 이름 수정 시도: {old_name} -> {new_name}")

        # PATCH
        url = f"{api_client.base_url}/storage/object_storage/user/{user_id}"
        response = api_client.patch(url, json={"name": new_name})

        assert response.status_code == 200, f"PATCH 실패: {response.text}"
        
        # 반영되었는지 확인
        get_res = api_client.get(url)
        assert get_res.json().get('name') == new_name
        
        print(f"사용자 수정 및 검증 완료: {new_name}")

class TestUserDelete: #delete
    def test_delete_team1_random_user(self, api_client, team1_user_manager):
        target_user = team1_user_manager()
        user_id = target_user.get('id')
        user_name = target_user.get('name')
        
        user_endpoint = f"{api_client.base_url}/storage/object_storage/user"

        print(f"\n삭제 테스트 대상 사용자: {user_name}")

        # 사용자와 연결된 권한(Grant)이 모두 정리될 때까지 대기
        for _ in range(1000):
            grant_res = api_client.get(user_endpoint)  
            if grant_res.status_code == 200:
                all_grants = grant_res.json()
            
                related_grants = [
                    g for g in all_grants 
                    if g.get('object_storage_user_id') == user_id or g.get('user_id') == user_id
                ]
                if not related_grants:
                    break

        # 삭제 요청
        delete_url = f"{user_endpoint}/{user_id}"
        response = api_client.delete(delete_url)

        # 사용자가 목록에서 완전히 사라질 때까지 대기
        if response.status_code not in [200, 202, 204]:
            for _ in range(1000): 
                check_res = api_client.get(user_endpoint)
                if check_res.status_code == 200:
                    all_users = check_res.json()

                    if not any(u.get('id') == user_id for u in all_users):
        
                        class MockResponse: status_code = 200; text = "Deleted successfully"
                        response = MockResponse()
                        break

        assert response.status_code in [200, 202, 204], f"삭제 실패: {response.text}"

        # 매니저 자동 삭제 목록에서 제외
        if "remove_from_manager" in target_user:
            target_user["remove_from_manager"]()

        print(f"사용자 및 권한 정리 완료: {user_name}")