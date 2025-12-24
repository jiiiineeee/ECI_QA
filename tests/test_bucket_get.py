import pytest

class TestBucketList:
    def test_get_bucket_list_details(self, api_client):
        endpoint = f"{api_client.base_url}/storage/object_storage"
        params = {"count": 50}

        response = api_client.get(endpoint, params=params)
        assert response.status_code == 200
        
        buckets = response.json()
        assert isinstance(buckets, list)

        if not buckets:
            pytest.skip("목록에 조회된 버킷이 없습니다.")

        for bucket in buckets:
            # 기본 식별 정보 필드 존재 여부 확인
            assert "id" in bucket, f"ID 필드 누락: {bucket.get('name', 'Unknown')}"
            assert "name" in bucket, "버킷 이름 필드 누락"
            assert "bucket_name" in bucket, "시스템용 버킷 네임 필드 누락"
            
            # 'activated'뿐만 아니라 삭제 중이거나 생성 중인 상태도 허용
            allowed_statuses = ["activated", "deleting", "requested", "activating", "error"]
            current_status = bucket.get("status")
            
            assert current_status in allowed_statuses, \
                f"버킷 {bucket['name']}의 상태가 정의되지 않은 값임: {current_status}"
            
            # 필수 설정 정보 확인
            assert "size_gib" in bucket, f"용량 정보 누락: {bucket['name']}"