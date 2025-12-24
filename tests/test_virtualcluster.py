import pytest


#----------Fixture----------
@pytest.fixture(scope="function")
def created_vc(api_client):
    payload = {
        "name":"team1-vc",
        "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "instance_type_id":"ebd06725-a089-4cf8-a0d1-cc7f50b94d17"
        }
    response = api_client.post(f"{api_client.base_url}/compute/virtual_cluster", json=payload)
    
    if response.status_code not in [200, 201]:
        pytest.fail(f"VC 생성 실패: {response.status_code}, {response.text}")
    
    vc_id = response.json()["id"]
    yield vc_id  # PATCH/DELETE 테스트에서 사용
    # 테스트 세션 종료 시 VM 삭제
    try:
        res = api_client.get(f"{api_client.base_url}/compute/virtual_cluster/{vc_id}")
        if res.status_code == 200 and res.json().get("status") != "deleted":
            api_client.delete(f"{api_client.base_url}/compute/virtual_cluster/{vc_id}")
    except Exception as e:
        print(f"이미 삭제된 VC 또는 삭제 실패: {e}")
        
        
# ---------- virtualcluster tests ----------
class TestVirtualCluster:
    def test_post_vc(self, api_client, created_vc):
        """
        created_vc fixture가 이미 VC 생성
        성공적으로 생성됐는지 확인
        """
        vc_id = created_vc
        assert vc_id is not None, f"vc생성실패{vc_id}"
        #fixture실행 후 확인
        endpoint = f"{api_client.base_url}/compute/virtual_cluster/{vc_id}"
        res = api_client.get(endpoint)
        assert res.status_code == 200, f"생성 후 VC 조회 실패: {res.text}"

        try:
            vc_detail = res.json()
        except ValueError:
            pytest.fail("GET response is not valid JSON after POST")

        #ID 확인
        assert vc_detail.get("id") == vc_id, f"생성 VC ID 불일치: {vc_detail.get('id')}"
    
    def test_get_vc_list(self, api_client):
        # vc 목록 조회
        endpoint = f"{api_client.base_url}/compute/virtual_cluster"

        response = api_client.get(endpoint)
        assert response.status_code == 200

        try:
            vc_list = response.json()
        except ValueError:
            pytest.fail("Response body is not valid JSON")
        assert isinstance(vc_list, list),f"VC 목록 조회 실패: {response.text}"

    def test_get_vc(self, api_client, created_vc):
        # 생성된 VC id가 목록에 있는지 확인
        endpoint =  f"{api_client.base_url}/compute/virtual_cluster/{created_vc}"
        response = api_client.get(endpoint)
        
        assert response.status_code == 200, f"생성된 VC 조회 실패: {response.text}"
        try:
            vc_detail = response.json()
        except ValueError:
            pytest.fail("Response body is not valid JSON")

        assert isinstance(vc_detail, dict)
        assert "id" in vc_detail, "[test_get_vc]'id'누락"
        assert vc_detail["id"] == created_vc
    
    def test_patch_vc(self, api_client, created_vc):
        vc_id = created_vc
        endpoint = f"{api_client.base_url}/compute/virtual_cluster/{vc_id}"

        payload = {"name":"team01-vc"}  # 바꾸고 싶은 값
        response = api_client.patch(endpoint, json=payload)

        assert response.status_code in [200, 204], f"수정 실패: {response.text}"
        
        # PATCH 후 실제 값 검증
        get_res = api_client.get(endpoint)
        assert get_res.status_code == 200, f"VC 조회 실패: {get_res.text}"

        try:
            vc_detail = get_res.json()
        except ValueError:
            pytest.fail("GET response is not valid JSON after PATCH")

        assert vc_detail.get("name") == payload["name"], f"VC name이 수정되지 않음: {vc_detail.get('name')}"
   
    def test_delete_vc(self, api_client, created_vc):
        vc_id = created_vc
        endpoint = f"{api_client.base_url}/compute/virtual_cluster/{vc_id}"

        response = api_client.delete(endpoint)
        print(response.status_code)
        assert response.status_code in [200, 202, 204], f"삭제 실패: {response.text}"
        # 삭제 이후 조회 검증
        get_res = api_client.get(endpoint)

        # 비동기 삭제 또는 soft delete 대응
        assert get_res.status_code in [404, 410, 200], (
            f"삭제 후 리소스 접근 가능: {get_res.status_code}"
        )
        if get_res.status_code == 200:
            try:
                body = get_res.json()
            except ValueError:
                pytest.fail("삭제 후 GET response가 유효한 json 형식이 아닙니다.")

            status = body.get("status")
            assert status == "deleted", f"삭제 실패: {status}"