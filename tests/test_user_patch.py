import pytest
import random

class TestUserPatch:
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