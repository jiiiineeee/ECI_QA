import pytest

class TestUserGrantPost:
    @pytest.mark.run(order=3)
    def test_create_user_grant(self, api_client):
        bucket_endpoint = f"{api_client.base_url}/storage/object_storage"
        user_endpoint = f"{api_client.base_url}/storage/object_storage/user"
        grant_endpoint = f"{api_client.base_url}/storage/object_storage/user_grant"

        # 버킷 목록 조회
        bucket_res = api_client.get(bucket_endpoint)
        target_bucket_id = [b['id'] for b in bucket_res.json() if b.get('name', '').startswith("Team1")][-1]

        # 사용자 목록 조회 (활성화 될때까지)
        target_user_id = None
        for _ in range(1000):
            user_res = api_client.get(user_endpoint)
            users = [u for u in user_res.json() if u.get('name', '').startswith("Team1")]
            
            if users and users[-1].get('status') == 'activated':
                target_user_id = users[-1]['id']
                break
        
        if not target_user_id:
            pytest.fail("사용자 활성화를 기다리다 타임아웃 되었습니다.")

        payload = {
            "object_storage_id": target_bucket_id,
            "object_storage_user_id": target_user_id,
            "permission": "read_write",
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"
        }

        response = api_client.post(grant_endpoint, json=payload)

        assert response.status_code == 200, f"권한 생성 실패: {response.text}"