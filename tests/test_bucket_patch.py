import pytest

class TestBucketPatch:
    def test_patch_team1_bucket_size(self, api_client, team1_bucket_manager):
    
        target_bucket = team1_bucket_manager()
        bucket_id = target_bucket.get('id')
        bucket_name = target_bucket.get('name')

        patch_url = f"{api_client.base_url}/storage/object_storage/{bucket_id}"
        payload = {"size_gib": 20}
        
        response = api_client.patch(patch_url, json=payload)

        assert response.status_code in [200, 204], f"PATCH 요청 실패: {response.text}"