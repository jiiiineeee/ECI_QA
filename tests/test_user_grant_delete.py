import pytest

class TestUserGrantDelete:
    @pytest.mark.run(order=7)
    def test_delete_team1_user_grant(self, api_client):
        grant_endpoint = f"{api_client.base_url}/storage/object_storage/user_grant"

        # 권한 목록 조회
        list_res = api_client.get(grant_endpoint)
        all_grants = list_res.json()
        
        assert len(all_grants) > 0, "삭제할 권한 목록이 비어있습니다. (데이터가 없어 테스트 불가)"
        
        # 삭제 대상 ID 추출
        target_id = all_grants[-1].get('id')
        if not target_id:
            pytest.fail("목록에 ID 정보가 포함되어 있지 않습니다.")

        delete_url = f"{grant_endpoint}/{target_id}"
        response = api_client.delete(delete_url)

        assert response.status_code == 200, f"삭제 실패: {response.text}"
        
        resp_json = response.json()
        assert resp_json.get("status") == "deleting"