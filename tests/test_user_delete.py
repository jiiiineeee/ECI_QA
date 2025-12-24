import pytest

class TestBucketDelete:
    @pytest.mark.run(order=8)
    def test_delete_team1_latest_bucket(self, api_client):
        user_endpoint = f"{api_client.base_url}/storage/object_storage/user"

        # 사용자 목록 조회
        list_res = api_client.get(user_endpoint)
        
        # 목록 조회 성공 여부 확인
        if list_res.status_code != 200:
            pytest.fail(f"목록 조회 실패: {list_res.text}")
            
        all_users = list_res.json()

        # "Team1"으로 시작하는 사용자 필터링
        team1_users = [b for b in all_users if isinstance(b, dict) and b.get('name', '').startswith("Team1")]

        if not team1_users:
            pytest.fail("삭제할 'Team1' 사용자가 존재하지 않습니다.")

        # 가장 최근 생성된 사용자킷 선택
        target = team1_users[-1]
        user_id = target['id']
        user_name = target['name']

        delete_url = f"{user_endpoint}/{user_id}"
        response = api_client.delete(delete_url)

        assert response.status_code in [200, 202, 204], f"삭제 실패: {response.text}"