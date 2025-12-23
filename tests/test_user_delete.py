import pytest

class TestBucketDelete:
    @pytest.mark.run(order=8)
    def test_delete_team1_latest_user(self, api_client):
        user_endpoint = f"{api_client.base_url}/storage/object_storage/user"

        # 사용자 목록 조회
        list_res = api_client.get(user_endpoint)
        
        if list_res.status_code != 200:
            pytest.fail(f"목록 조회 실패: {list_res.text}")
            
        all_users = list_res.json()

        # "Team1"로 시작하는 사용자 필터링
        team1_users = [b for b in all_users if isinstance(b, dict) and b.get('name', '').startswith("Team1")]

        if not team1_users:
            pytest.fail("삭제할 'Team1' 사용자가 존재하지 않습니다.")

        # 가장 최근 생성된 사용자, 버킷 선택
        target = team1_users[-1]
        user_id = target['id']
        user_name = target['name']

        for _ in range(1000):
                    grant_res = api_client.get(user_endpoint)
                    if grant_res.status_code == 200:
                        all_grants = grant_res.json()
                        # 사용자와 연결된 권한이 남아있는지 확인
                        related_grants = [
                            g for g in all_grants 
                            if g.get('object_storage_user_id') == user_id or g.get('user_id') == user_id
                        ]
                        if not related_grants:
                            break

        delete_url = f"{user_endpoint}/{user_id}"
        response = api_client.delete(delete_url)

        # user가 사라질 때까지 사용자 목록 조회를 통해 확인
        if response.status_code not in [200, 202, 204]:
            for _ in range(1000): 
                check_res = api_client.get(user_endpoint)
                if check_res.status_code == 200:
                    all_users = check_res.json()
            
                    if not any(u.get('id') == user_id for u in all_users):
                        print(f"사용자 {user_id}가 목록에서 사라졌습니다 (삭제 완료).")
                        response.status_code = 200 
                        break

        assert response.status_code in [200, 202, 204], f"삭제 실패: {response.text}"