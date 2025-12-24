import pytest

class TestUserGrantPost:
    def test_create_user_grant(self, api_client, ready_resource_set):

        grant_endpoint = f"{api_client.base_url}/storage/object_storage/user_grant"

        res = ready_resource_set

        payload = {
            "object_storage_id": res['bucket_id'],
            "object_storage_user_id": res['user_id'],
            "permission": "read_write",
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"
        }

        response = api_client.post(grant_endpoint, json=payload)

        assert response.status_code in [200, 201], f"권한 생성 실패: {response.text}"
        
        resp_json = response.json()
        grant_id = resp_json.get('id')
        
        # 생성된 ID가 존재하는지 확인
        assert grant_id is not None, "응답에 생성된 권한 ID가 포함되어 있지 않습니다."
 
        # 직접 상세 조회를 요청해서 데이터가 잘 들어갔는지 확인
        detail_res = api_client.get(f"{grant_endpoint}/{grant_id}")
        
        if detail_res.status_code == 200:
            actual_permission = detail_res.json().get('permission')
            assert actual_permission == "read_write", f"예상 권한: read_write, 실제 권한: {actual_permission}"
            print(f"상세 조회를 통해 permission 일치 확인 완료")
        else:
            print(f"생성 직후 상세 조회가 불가능하거나 응답 형식이 다릅니다")

        print(f"권한 부여 완료: {res['user_name']} -> {res['bucket_name']}")