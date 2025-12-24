import pytest

class TestBucket:
    def test_create_bucket_simple(self, api_client, get_next_name):
        endpoint = f"{api_client.base_url}/storage/object_storage"
        
        for i in range(3):
            new_name = get_next_name("bucket")
    
            payload = {
                "name": new_name,
                "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
                "size_gib": 10,
                "tags": {}
            }
            
            response = api_client.post(endpoint, json=payload)
            
            # 에러가 나면 다른 이름을 생성
            if response.status_code == 409:
                #print(f"\n이름 중복 발생 ({new_name}), 다른 랜덤 이름으로 재시도")
                continue
            break

        assert response.status_code in [200, 201], f"생성 실패: {response.text}"
        
        #res_data = response.json()
        #print(f"\n생성된 버킷 이름: {new_name}, ID: {res_data.get('id')}")