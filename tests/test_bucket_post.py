import pytest
import re

class TestBucket:
    @pytest.mark.run(order=1)
    def test_create_bucket_simple(self, api_client):
        storage_endpoint = f"{api_client.base_url}/storage/object_storage"

        # 1. 기존 버킷 목록 조회
        list_response = api_client.get(storage_endpoint)
        assert list_response.status_code == 200, "버킷 목록 조회 실패"

        # API 응답이 리스트 형태인 경우 직접 할당
        buckets = list_response.json()
        
        # 2. Team1-bucketXX 형식의 이름에서 숫자만 추출하여 최대값 찾기
        max_num = 0
        pattern = re.compile(r"Team1-bucket(\d+)")
        
        if isinstance(buckets, list):
            for bucket in buckets:
                name = bucket.get('name', '')
                match = pattern.search(name)
                if match:
                    num = int(match.group(1))
                    if num > max_num:
                        max_num = num

        # 3. 새로운 버킷 이름 생성 (최대값 + 1)
        new_bucket_name = f"Team1-bucket{max_num + 1:02d}"
        
        # 4. 새 버킷 생성 요청
        payload = {
            "name": new_bucket_name,
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "size_gib": 10,
            "tags": {}
        }

        print(f"생성할 버킷 이름: {new_bucket_name}")

        response = api_client.post(storage_endpoint, json=payload)
    
        assert response.status_code in [200, 201], f"생성 실패: {response.text}"