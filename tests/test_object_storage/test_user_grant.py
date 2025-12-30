import pytest
from data.object_payload import get_user_grant_payload as create_grant_payload

class TestUserGrantList: # get
    def test_get_user_grant_details(self, api_client, ready_resource_set, grant_cleanup_manager):
        endpoint = f"{api_client.base_url}/storage/object_storage/user_grant"
        
        res = ready_resource_set
        grant_cleanup_manager["user_ids"].append(res['user_id'])
        grant_cleanup_manager["bucket_ids"].append(res['bucket_id'])

        from data.object_payload import get_user_grant_payload as create_grant_payload
        setup_payload = create_grant_payload(res['bucket_id'], res['user_id'])
        setup_res = api_client.post(endpoint, json=setup_payload)
        
        if setup_res.status_code in [200, 201]:
            grant_id = setup_res.json().get('id')
            grant_cleanup_manager["grant_ids"].append(grant_id)

        params = {"count": 50}
        response = api_client.get(endpoint, params=params)
        
        assert response.status_code == 200, f"권한 조회 실패: {response.text}"
        
        grants = response.json()
        assert isinstance(grants, list), "응답 데이터가 리스트 형식이 아닙니다."
        assert len(grants) > 0, "데이터를 생성했음에도 불구하고 목록이 비어있습니다."

        found = any(g.get('id') == grant_id for g in grants)
        assert found, f"생성된 권한 ID({grant_id})가 목록에 존재하지 않습니다."

class TestUserGrantPost: #post
    def test_create_user_grant(self, api_client, ready_resource_set, grant_cleanup_manager):

        grant_endpoint = f"{api_client.base_url}/storage/object_storage/user_grant"
        res = ready_resource_set

        grant_cleanup_manager["user_ids"].append(res['user_id'])
        grant_cleanup_manager["bucket_ids"].append(res['bucket_id'])

        payload = create_grant_payload(res['bucket_id'], res['user_id'])
        response = api_client.post(grant_endpoint, json=payload)
        assert response.status_code in [200, 201], f"권한 생성 실패: {response.text}"

        grant_id = response.json().get('id')
        grant_cleanup_manager["grant_ids"].append(grant_id)
        
        resp_json = response.json()
        grant_id = resp_json.get('id')
        if grant_id:
            grant_cleanup_manager["grant_ids"].append(grant_id)
        
        assert grant_id is not None, "응답에 생성된 권한 ID가 포함되어 있지 않습니다."
        detail_res = api_client.get(f"{grant_endpoint}/{grant_id}")
        
        detail_res = api_client.get(f"{grant_endpoint}/{grant_id}")
        assert detail_res.status_code == 200
        assert detail_res.json().get('permission') == "read_write"

class TestUserGrantPatch: #patch
    def test_patch_team1_user_grant(self, api_client, ready_resource_set, grant_cleanup_manager):

        grant_endpoint = f"{api_client.base_url}/storage/object_storage/user_grant"
        res = ready_resource_set

        grant_cleanup_manager["user_ids"].append(res['user_id'])
        grant_cleanup_manager["bucket_ids"].append(res['bucket_id'])

        setup_payload = create_grant_payload(res['bucket_id'], res['user_id'])
        setup_res = api_client.post(grant_endpoint, json=setup_payload)
        grant_id = setup_res.json().get('id')
        if grant_id:
            grant_cleanup_manager["grant_ids"].append(grant_id)
 
        grant_ready = False
        for _ in range(100):
            g_res = api_client.get(f"{grant_endpoint}/{grant_id}")
            if g_res.status_code == 200 and g_res.json().get('status') == 'activated':
                grant_ready = True
                break
        
        if not grant_ready:
            pytest.fail(f"권한(ID: {grant_id}) 활성화 대기 타임아웃")

        patch_payload = {"permission": "read_only"}
        response = api_client.patch(f"{grant_endpoint}/{grant_id}", json=patch_payload)

        assert response.status_code == 200
        check_res = api_client.get(f"{grant_endpoint}/{grant_id}")
        assert check_res.json().get('permission') == "read_only"

class TestUserGrantDelete: #delete
    def test_delete_team1_user_grant(self, api_client, ready_resource_set, grant_cleanup_manager):

        grant_endpoint = f"{api_client.base_url}/storage/object_storage/user_grant"
        res = ready_resource_set

        grant_cleanup_manager["user_ids"].append(res['user_id'])
        grant_cleanup_manager["bucket_ids"].append(res['bucket_id'])

        target_user_name = res['user_name']

        setup_payload = create_grant_payload(res['bucket_id'], res['user_id'])
        setup_res = api_client.post(grant_endpoint, json=setup_payload)
        assert setup_res.status_code in [200, 201], f"사용자({target_user_name}) 권한 생성 실패"

        grant_id = setup_res.json().get('id')
        if grant_id:
            grant_cleanup_manager["grant_ids"].append(grant_id)
        
        grant_id = setup_res.json().get('id')

        grant_ready = False
        for _ in range(500):
            g_res = api_client.get(f"{grant_endpoint}/{grant_id}")
            if g_res.status_code == 200 and g_res.json().get('status') == 'activated':
                grant_ready = True
                break

        if not grant_ready:
            pytest.fail(f"사용자({target_user_name})의 권한 활성화 타임아웃")

        delete_url = f"{grant_endpoint}/{grant_id}"
        response = api_client.delete(delete_url)

        assert response.status_code == 200, f"삭제 요청 실패: {response.text}"
        
        resp_json = response.json()
        assert resp_json.get("status") == "deleting", "응답 상태가 'deleting'이 아닙니다."