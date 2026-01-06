import pytest
from utils.logger import Log
from data.compute_payloads import compute_patch_name


class TestVirtualMachine:
    
    def test_post_vm(self, api_client, created_vm):
        vm_id = created_vm        
        assert vm_id is not None, "VM 생성 실패: ID가 None임"
        
        endpoint = f"{api_client.BASE_URL}/compute/virtual_machine/{vm_id}"
        res = api_client.get(endpoint)
        
        assert res.status_code == 200, f"생성 후 VM 조회 실패: {res.text}"
        
        try:
            vm_detail = res.json()
            Log.i(f"조회 성공: Name={vm_detail.get('name')}, Status={vm_detail.get('status')}")
        except ValueError:
            Log.d("❌ 응답 데이터가 유효한 JSON 형식이 아닙니다.")
            pytest.fail("GET response is not valid JSON after VM POST")

        assert vm_detail.get("id") == vm_id
        Log.i("✅ VM 생성 및 데이터 일치 확인 완료")

    def test_get_vm_list(self, api_client):
        Log.i("▶ [LIST] VM 목록 조회 테스트")
        endpoint = f"{api_client.BASE_URL}/compute/virtual_machine"
        response = api_client.get(endpoint)
        
        assert response.status_code == 200
        
        vm_list = response.json()
        Log.i(f"✅ 목록 조회 성공 (현재 총 {len(vm_list)}개의 VM 존재)")
        assert isinstance(vm_list, list)

    def test_get_vm(self, api_client, created_vm):
        Log.i(f"▶ [GET] VM 단건 상세 조회 (ID: {created_vm})")
        endpoint = f"{api_client.BASE_URL}/compute/virtual_machine/{created_vm}"
        response = api_client.get(endpoint)
        
        assert response.status_code == 200
        vm_detail = response.json()
        
        Log.i(f"✅ 상세 데이터 수신 완료: {vm_detail.get('name')}")
        assert vm_detail["id"] == created_vm
    
    def test_patch_vm(self, api_client, created_vm):
        vm_id = created_vm
        Log.i(f"▶ [PATCH] VM 정보 수정 테스트 (ID: {vm_id})")
        
        endpoint = f"{api_client.BASE_URL}/compute/virtual_machine/{vm_id}"
        payload = compute_patch_name("team01-vm-updated") 
        
        response = api_client.patch(endpoint, json=payload)
        Log.i(f"PATCH 요청 발송 -> 상태 코드: {response.status_code}")
        assert response.status_code in [200, 204]
        
        # 실제 반영 여부 확인
        get_res = api_client.get(endpoint)
        vm_detail = get_res.json()
        Log.i(f"수정 결과 확인: Expected Name='{payload['name']}', Actual Name='{vm_detail.get('name')}'")
        
        assert vm_detail.get("name") == payload["name"]
        Log.i("✅ VM 이름 수정 검증 완료")
    
    def test_delete_vm(self, api_client, created_vm):
        vm_id = created_vm
        Log.i(f"▶ [DELETE] VM 삭제 테스트 (ID: {vm_id})")
        
        endpoint = f"{api_client.BASE_URL}/compute/virtual_machine/{vm_id}"
        response = api_client.delete(endpoint)
        Log.i(f"삭제 요청 결과: {response.status_code}")
        
        assert response.status_code in [200, 202, 204]
        
        # 삭제 후 상태 검증
        get_res = api_client.get(endpoint)
        if get_res.status_code == 200:
            vm_detail = get_res.json()
            Log.i(f"Soft Delete 확인: 현재 상태 = {vm_detail.get('status')}")
            assert vm_detail.get("status") == "deleted"
        else:
            Log.i(f"Hard Delete 확인: 응답 코드 = {get_res.status_code}")
            assert get_res.status_code in [404, 410]
            
        Log.i(f"✅ VM 삭제 검증 완료 (ID: {vm_id})")