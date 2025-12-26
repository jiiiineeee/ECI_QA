import pytest

#---------Fixture----------
@pytest.fixture(scope="function")
def created_vm(api_client):
    payload = {
            "name":"team1-vm",
            "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "instance_type_id":"4c08f395-0679-4abc-a38d-ca108c0e1a42",
            "always_on":False,
            "dr":False,
            "username":"elice",
            "password":"VMcreateteam1",
            "on_init_script":""
    }
    response = api_client.post(f"{api_client.base_url}/compute/virtual_machine", json=payload)
    
    if response.status_code not in [200, 201]:
        pytest.fail(f"VM 생성 실패: {response.status_code}, {response.text}")
    
    vm_id = response.json()["id"]
    yield vm_id  # PATCH/DELETE 테스트에서 사용
    # 테스트 세션 종료 시 VM 삭제
    try:
        get_res = api_client.get(f"{api_client.base_url}/compute/virtual_machine/{vm_id}")
        if get_res.status_code == 200 and get_res.json().get("status") != "deleted":
            api_client.delete(f"{api_client.base_url}/compute/virtual_machine/{vm_id}")
    except Exception as e:
        print(f"이미 삭제된 VM 또는 삭제 실패: {e}")


# ------------virtualmachineTest-------------
class TestVirtualMachine:
    def test_post_vm(self, api_client, created_vm):
        """
        created_vm fixture에서 이미 VM 생성
        성공적으로 생성됐는지 확인
        """
        vm_id = created_vm
        assert vm_id is not None, "VM 생성 실패: ID가 None임"

        # 생성 후 GET으로 실제 존재 여부 확인
        endpoint = f"{api_client.base_url}/compute/virtual_machine/{vm_id}"
        res = api_client.get(endpoint)
        assert res.status_code == 200, f"생성 후 VM 조회 실패: {res.text}"

        try:
            vm_detail = res.json()
        except ValueError:
            pytest.fail("GET response is not valid JSON after VM POST")

        assert vm_detail.get("id") == vm_id, f"생성 VM ID 불일치: {vm_detail.get('id')}"

    def test_get_vm_list(self, api_client):
        # vm 목록 조회
        endpoint = f"{api_client.base_url}/compute/virtual_machine"

        response = api_client.get(endpoint)
        assert response.status_code == 200, f"VM 목록 조회 실패: {response.text}"

        try:
            vm_list = response.json()
        except ValueError:
            pytest.fail("Response body is not valid JSON")
        assert isinstance(vm_list, list), "VM list should be a list"

    def test_get_vm(self, api_client, created_vm):
        # 생성된 VM id가 목록에 있는지 확인
        endpoint =  f"{api_client.base_url}/compute/virtual_machine/{created_vm}"
        response = api_client.get(endpoint)
        
        assert response.status_code == 200, f"VM 단건 조회 실패: {response.text}"
        try:
            vm_detail = response.json()
        except ValueError:
            pytest.fail("GET response is not valid JSON")

        assert isinstance(vm_detail, dict)
        assert "id" in vm_detail, "VM detail missing 'id'"
        assert vm_detail["id"] == created_vm
    
    def test_patch_vm(self, api_client, created_vm):
        vm_id = created_vm
        endpoint = f"{api_client.base_url}/compute/virtual_machine/{vm_id}"

        payload = {"name":"team01-vm"}  # 바꾸고 싶은 값
        response = api_client.patch(endpoint, json=payload)

        assert response.status_code in [200, 204], f"수정 실패: {response.text}"
        # PATCH 후 실제 값 GET으로 확인
        get_res = api_client.get(endpoint)
        assert get_res.status_code == 200, f"VM 조회 실패: {get_res.text}"

        try:
            vm_detail = get_res.json()
        except ValueError:
            pytest.fail("GET response is not valid JSON after PATCH")

        assert vm_detail.get("name") == payload["name"], f"VM name이 수정되지 않음: {vm_detail.get('name')}"
    
    def test_delete_vm(self, api_client, created_vm):
        vm_id = created_vm
        endpoint = f"{api_client.base_url}/compute/virtual_machine/{vm_id}"

        # DELETE 요청
        response = api_client.delete(endpoint)
        assert response.status_code in [200, 202, 204], f"VM 삭제 실패: {response.text}"

        # 삭제 후 GET 검증
        get_res = api_client.get(endpoint)
        if get_res.status_code == 200:
            # soft delete
            try:
                vm_detail = get_res.json()
            except ValueError:
                pytest.fail("GET response is not valid JSON after DELETE")
            assert vm_detail.get("status") == "deleted", f"VM 상태가 deleted가 아님: {vm_detail.get('status')}"
        else:
            # hard delete
            assert get_res.status_code in [404, 410], f"삭제 후 VM 접근 가능: {get_res.status_code}"