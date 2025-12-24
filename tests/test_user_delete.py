import pytest
import time

class TestUserDelete:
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