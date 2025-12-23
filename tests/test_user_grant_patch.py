import pytest

class TestUserGrantPatch:
    @pytest.mark.run(order=6)
    def test_patch_team1_user_grant(self, api_client):
        grant_endpoint = f"{api_client.base_url}/storage/object_storage/user_grant"

        # 생성된 권한 목록 조회
        list_res = api_client.get(grant_endpoint)
        if list_res.status_code != 200:
            pytest.fail(f"권한 목록 조회 실패: {list_res.text}")
            
        all_grants = list_res.json()

        # 수정할 대상 찾기
        if not all_grants:
            pytest.fail("수정할 권한 내역이 존재하지 않습니다.")
        
        target_grant = all_grants[-1] 
        target_id = target_grant['id']

        payload = {
            "permission": "read_only"
        }

        url = f"{grant_endpoint}/{target_id}"
        response = api_client.patch(url, json=payload)

        assert response.status_code == 200, f"권한 수정 실패: {response.text}"