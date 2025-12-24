import pytest

class TestBucketPatch:
    def test_patch_team1_bucket_size(self, api_client, team1_bucket_manager):
        target_bucket = team1_bucket_manager()
        bucket_id = target_bucket.get('id')
        #bucket_name = target_bucket.get('name')

        #print(f"\n[INFO] 패치 대상 버킷: {bucket_name} (ID: {bucket_id})")

        # PATCH
        patch_url = f"{api_client.base_url}/storage/object_storage/{bucket_id}"
        payload = {"size_gib": 20}
        
        patch_response = api_client.patch(patch_url, json=payload)
        assert patch_response.status_code in [200, 204], f"PATCH 실패: {patch_response.text}"

        get_response = api_client.get(patch_url)
        updated_data = get_response.json()
        
        assert updated_data.get('size_gib') == 20
        #print(f"버킷 사이즈 변경 완료: 10 -> {updated_data.get('size_gib')}")

        # 이 테스트가 끝나면 team1_bucket_manager가 이 버킷을 자동으로 지워줍니다.