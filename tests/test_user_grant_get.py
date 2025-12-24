import pytest

class TestUserGrantList:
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