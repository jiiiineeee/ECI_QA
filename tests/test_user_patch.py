import pytest
import re

class TestUserPatch:
    @pytest.mark.run(order=4)
    def test_patch_team1_latest_user(self, api_client):
        user_endpoint = f"{api_client.base_url}/storage/object_storage/user"

        # 사용자 목록 조회
        list_res = api_client.get(user_endpoint)
        if list_res.status_code != 200:
            pytest.fail(f"목록 조회 실패 상태코드: {list_res.status_code}, 응답내용: {list_res.text}")
            
        all_users = list_res.json()

        # "Team1"으로 시작하는 사용자 필터링
        team1_users = [u for u in all_users if isinstance(u, dict) and u.get('name', '').startswith("Team1")]
        
        if not team1_users:
            pytest.fail("수정할 Team1 대상 사용자가 없습니다.")

        target = team1_users[-1]
        current_name = target.get('name', '')
        
        # 정규표현식으로 마지막 숫자 추출
        match = re.search(r'(\d+)$', current_name)
        if match:
            current_num = int(match.group(1))
            new_name = re.sub(r'\d+$', f"{current_num + 1:02d}", current_name)
        else:
            new_name = f"{current_name}_updated"

        url = f"{user_endpoint}/{target['id']}"
        payload = {"name": new_name}
        
        response = api_client.patch(url, json=payload)

        assert response.status_code == 200, f"수정 실패: {response.text}"