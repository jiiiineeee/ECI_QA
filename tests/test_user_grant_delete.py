import pytest

class TestUserGrantDelete:
    def test_delete_team1_user_grant(self, api_client, ready_resource_set):

        grant_endpoint = f"{api_client.base_url}/storage/object_storage/user_grant"

        res = ready_resource_set
        target_user_name = res['user_name']
        target_bucket_name = res['bucket_name']

        setup_payload = {
            "object_storage_id": res['bucket_id'],
            "object_storage_user_id": res['user_id'],
            "permission": "read_write",
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"
        }
        setup_res = api_client.post(grant_endpoint, json=setup_payload)
        assert setup_res.status_code in [200, 201], f"사용자({target_user_name}) 권한 생성 실패"
        
        grant_id = setup_res.json().get('id')
        print(f"권한 생성 성공")

        # 권한이 'activated' 상태가 될 때까지 대기
        grant_ready = False
        for _ in range(100):
            g_res = api_client.get(f"{grant_endpoint}/{grant_id}")
            if g_res.status_code == 200 and g_res.json().get('status') == 'activated':
                grant_ready = True
                break

        if not grant_ready:
            pytest.fail(f"사용자({target_user_name})의 권한 활성화 타임아웃")

        # 권한 삭제 요청
        delete_url = f"{grant_endpoint}/{grant_id}"
        response = api_client.delete(delete_url)

        assert response.status_code == 200, f"삭제 요청 실패: {response.text}"
        
        resp_json = response.json()
        assert resp_json.get("status") == "deleting", "응답 상태가 'deleting'이 아닙니다."
        
        print(f"\nUser({target_user_name}) -> Bucket({target_bucket_name}) 권한 삭제 완료")