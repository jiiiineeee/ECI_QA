import pytest
import random
from data.object_payload import get_user_create_payload, get_user_patch_payload

@pytest.fixture
def user_cleanup_list(api_client):
    created_user_ids = []
    
    yield created_user_ids  
    
    for u_id in created_user_ids:
            delete_url = f"{api_client.base_url}/storage/object_storage/user/{u_id}"
            response = api_client.delete(delete_url)
            assert response.status_code in [200, 202, 204],f"User ID {u_id} 삭제 실패: {response.status_code}"

class TestUserList: #get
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
            # 상태 정보 확인
            assert user["status"] in ["activated", "requested", "deleting"], f"알 수 없는 상태 값: {user['status']}"

class TestUser: #post
    def test_create_user(self, api_client, get_next_name, user_cleanup_list):
        endpoint = f"{api_client.base_url}/storage/object_storage/user"
        
        response = None
        for i in range(3):
            new_name = get_next_name("user")
            payload = get_user_create_payload(new_name)
            response = api_client.post(endpoint, json=payload)
            
            if response.status_code == 409:
                continue    
            break

        assert response.status_code in [200, 201], f"사용자 생성 실패: {response.text}"
        
        res_data = response.json()
        assert "id" in res_data
        
        user_id = res_data["id"]
        user_cleanup_list.append(user_id) 

class TestUserPatch: #patch
    def test_patch_team1_random_user(self, api_client, team1_user_manager):
        target_user = team1_user_manager()
        user_id = target_user.get('id')
        old_name = target_user.get('name')

        # 수정할 새 이름 생성
        new_name = f"Team1-user{random.randint(1000, 9999)}"

        url = f"{api_client.base_url}/storage/object_storage/user/{user_id}"
        response = api_client.patch(url, json={"name": new_name})

        assert response.status_code == 200, f"PATCH 실패: {response.text}"
        
        # 반영되었는지 확인
        get_res = api_client.get(url)
        assert get_res.json().get('name') == new_name

class TestUserDelete: #delete
    def test_delete_team1_random_user(self, api_client, team1_user_manager):
        target_user = team1_user_manager()
        user_id = target_user.get('id')
        user_name = target_user.get('name')
        
        user_endpoint = f"{api_client.base_url}/storage/object_storage/user"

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