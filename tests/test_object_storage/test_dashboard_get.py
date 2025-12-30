import pytest

class TestObjectStorageDashboard:
    def test_get_dashboard_summary(self, api_client):
        user_endpoint = f"{api_client.base_url}/storage/object_storage/user"
        bucket_endpoint = f"{api_client.base_url}/storage/object_storage"

        user_res = api_client.get(user_endpoint, params={"filter_status": "activated"})
        active_users = user_res.json()
        
        bucket_res = api_client.get(bucket_endpoint)
        active_buckets = bucket_res.json()
    
        total_usage_gib = sum(bucket.get("size_gib", 0) for bucket in active_buckets)
        assert isinstance(total_usage_gib, (int, float)), "총 사용량은 숫자형이어야 합니다."