import pytest
import re

class TestUser:
    @pytest.mark.run(order=2)
    def test_create_user(self, api_client):
        endpoint = f"{api_client.base_url}/storage/object_storage/user"

        # 기존 사용자 목록 조회
        list_response = api_client.get(endpoint)
        assert list_response.status_code == 200, "목록 조회 실패"
        users = list_response.json()
        
        # ID에서 숫자만 추출하여 최대값 찾기
        max_num = 0
        pattern = re.compile(r"Team1-user(\d+)")
        
        if isinstance(users, list):
            for user in users:
                # user가 딕셔너리 형태라고 가정
                name = user.get('name', '')
                match = pattern.search(name)
                if match:
                    num = int(match.group(1))
                    if num > max_num:
                        max_num = num

        # 새로운 ID 생성 (최대값 + 1)
        new_user_id = f"Team1-user{max_num + 1:02d}"
        
        payload = {
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "name": new_user_id,
            "tags": {}
        }

        response = api_client.post(endpoint, json=payload)
        assert response.status_code == 200, f"생성 실패: {response.text}"