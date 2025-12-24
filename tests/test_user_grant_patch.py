import pytest

class TestUserGrantPatch:
    def test_patch_team1_user_grant(self, api_client, ready_resource_set):

        grant_endpoint = f"{api_client.base_url}/storage/object_storage/user_grant"
        
        res = ready_resource_set
        print(f"\n준비 완료: {res['user_name']},{res['bucket_name']}")

        setup_payload = {
            "object_storage_id": res['bucket_id'],
            "object_storage_user_id": res['user_id'],
            "permission": "read_write",
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"
        }
        setup_res = api_client.post(grant_endpoint, json=setup_payload)
        grant_id = setup_res.json().get('id')

        # 권한 활성화 대기 
        grant_ready = False
        for _ in range(100):
            g_res = api_client.get(f"{grant_endpoint}/{grant_id}")
            if g_res.status_code == 200 and g_res.json().get('status') == 'activated':
                grant_ready = True
                break
        
        if not grant_ready:
            pytest.fail(f"권한(ID: {grant_id}) 활성화 대기 타임아웃")

        # 권한 수정
        patch_payload = {"permission": "read_only"}
        response = api_client.patch(f"{grant_endpoint}/{grant_id}", json=patch_payload)

        assert response.status_code == 200
        check_res = api_client.get(f"{grant_endpoint}/{grant_id}")
        assert check_res.json().get('permission') == "read_only"