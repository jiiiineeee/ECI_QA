import pytest

class TestObjectStorageDashboard:
    @pytest.mark.run(order=10)
    def test_get_dashboard_summary(self, api_client):
        user_endpoint = f"{api_client.base_url}/storage/object_storage/user"
        bucket_endpoint = f"{api_client.base_url}/storage/object_storage"

        # 사용자 현황 확인 (활성화된 사용자 수)
        user_res = api_client.get(user_endpoint, params={"filter_status": "activated"})
        active_users = user_res.json()
        user_count = len(active_users)
        
        # 버킷 현황 및 총 사용량 확인
        bucket_res = api_client.get(bucket_endpoint)
        active_buckets = bucket_res.json()
        bucket_count = len(active_buckets)
        
        # 명세서의 size_gib 필드를 합산하여 총 사용량 계산
        total_usage_gib = sum(bucket.get("size_gib", 0) for bucket in active_buckets)
        
        assert isinstance(total_usage_gib, (int, float)), "총 사용량은 숫자형이어야 합니다."

        """
        print(f"\n[대시보드 실시간 현황]")
        print(f"- 활성 버킷: {bucket_count}")
        print(f"- 사용자: {user_count}")
        print(f"- 총 사용량: {total_usage_gib} GB")

        """