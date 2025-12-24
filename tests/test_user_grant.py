import pytest

class TestUserGrantList: #get
    @pytest.mark.run(order=4)
    def test_get_user_grant_details(self, api_client):
        endpoint = f"{api_client.base_url}/storage/object_storage/user_grant"
        params = {"count": 50}

        response = api_client.get(endpoint, params=params)
        assert response.status_code == 200, f"권한 조회 실패: {response.text}"
        
        grants = response.json()
        assert isinstance(grants, list), "응답 데이터가 리스트 형식이 아닙니다."

        if not grants:
            pytest.skip("현재 설정된 사용자 권한 내역이 없습니다.")

        # 각 권한 항목의 상세 데이터 검증 
        for grant in grants:
            # 필수 식별 필드 확인
            assert "id" in grant, "권한 ID 누락"
            assert "object_storage_user_id" in grant, "연결된 사용자 ID 누락"
            assert "object_storage_id" in grant, "연결된 버킷(스토리지) ID 누락"
            
            assert "permission" in grant, "권한 종류(Permission) 필드 누락"
            assert grant["permission"] in ["read_only", "read_write"], f"알 수 없는 권한 값: {grant['permission']}"
            
            assert "status" in grant, "상태(Status) 필드 누락"
            assert grant["status"] == "activated", f"권한이 활성화 상태가 아님: {grant['status']}"
            
            assert isinstance(grant.get("tags"), dict), "tags 필드는 dict 형태여야 합니다."

        #print(f"\n총 {len(grants)}개의 사용자 권한 내역을 확인했습니다.")

class TestUserGrantPost: #post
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

class TestUserGrantPatch: #patch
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

class TestUserGrantDelete: #delete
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