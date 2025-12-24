import pytest

class TestUser:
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