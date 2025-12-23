import pytest
import os

class TestBucket:
    @pytest.mark.run(order=1)
    def test_create_bucket_simple(self, api_client):
        num_file = os.path.join('data', 'bucket_number.txt')
        current_num = int(open(num_file, 'r').read()) if os.path.exists(num_file) else 0
        bucket_name = f"Team1-bucket{current_num + 1:02d}"

        with open(num_file, 'w') as f: 
            f.write(str(current_num + 1))
        
        payload = {
            "name": bucket_name,
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "size_gib": 10,
            "tags": {}
        }

        storage_endpoint = f"{api_client.base_url}/storage/object_storage"
        response = api_client.post(storage_endpoint, json=payload)
    
        assert response.status_code in [200, 201], f"생성 실패: {response.text}"
