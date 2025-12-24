import pytest

class TestUserList:
    @pytest.mark.run(order=4)
    def test_get_user_list_details(self, api_client):
        endpoint = f"{api_client.base_url}/storage/object_storage/user"
        params = {"count": 50}

        response = api_client.get(endpoint, params=params)
        assert response.status_code == 200, f"사용자 조회 실패: {response.text}"
        
        users = response.json()
        assert isinstance(users, list), "응답 데이터가 리스트 형식이 아닙니다."

        if not users:
            pytest.skip("현재 등록된 사용자가 없습니다.")

        for user in users:
            # 필수 식별 및 보안 필드 확인
            assert "id" in user, "사용자 ID 누락"
            assert "name" in user, "사용자 이름 누락"
            assert "access_key" in user, "Access Key 누락"
            assert "secret_key" in user, "Secret Key 누락"
            
            # 상태 정보 확인
            assert "status" in user, "상태(Status) 필드 누락"
            assert user["status"] in ["activated", "requested", "deleting"], f"알 수 없는 상태 값: {user['status']}"
            
            assert isinstance(user.get("tags"), dict), "tags 필드는 dict 형태여야 합니다."

        #print(f"\n총 {len(users)}명의 사용자 목록을 확인했습니다.")