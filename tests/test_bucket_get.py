import pytest

class TestBucketList:
    @pytest.mark.run(order=4)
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
            # 기본 식별 정보 확인
            assert "id" in bucket, f"ID 필드 누락: {bucket.get('name')}"
            assert "name" in bucket, "버킷 이름 필드 누락"
            assert "bucket_name" in bucket, "시스템용 버킷 네임(eci-...) 필드 누락"
            
            # 상태 및 설정 정보 확인
            assert bucket["status"] == "activated", f"버킷 {bucket['name']}이 활성 상태가 아님"
            assert "size_gib" in bucket, "용량(size_gib) 정보 누락"
            
            assert isinstance(bucket.get("tags"), dict), "tags 필드가 dict 형식이 아님"

        #print(f"\n총 {len(buckets)}개의 버킷 리스트를 확인했습니다.")