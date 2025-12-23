import pytest
import os

class TestUser:
    @pytest.mark.run(order=3)
    def test_create_user(self, api_client):
        num_file = os.path.join('data', 'user_number.txt')
        current_num = int(open(num_file, 'r').read()) if os.path.exists(num_file) else 0
        user_id = f"Team1-user{current_num + 1:02d}"

        with open(num_file, 'w') as f: 
            f.write(str(current_num + 1))
    
        payload = {
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "name": user_id,
            "tags": {}
        }

        endpoint = f"{api_client.base_url}/storage/object_storage/user"
        print(f"테스트 중인 최종 URL: {endpoint}")

        response = api_client.post(endpoint, json=payload)
    
        assert response.status_code == 200, f"생성 실패: {response.text}"