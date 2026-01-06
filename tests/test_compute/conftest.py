import pytest
from data.compute_payloads import (
    compute_vm_payload,
    compute_vc_payload
    )
from utils.logger import Log

#----------Fixture----------
@pytest.fixture(scope="function")
def created_vm(api_client):
    payload = compute_vm_payload()
    Log.i("[Fixture-VM] 테스트용 VM 생성 요청 시작")
    response = api_client.post(f"{api_client.BASE_URL}/compute/virtual_machine", json=payload)
    
    if response.status_code not in [200, 201]:
        pytest.fail(f"VM 생성 실패: {response.status_code}, {response.text}")
    vm_id = response.json()["id"]
    Log.i(f"✅ [Fixture-VM] 생성 완료 (ID: {vm_id})")
    yield vm_id  # PATCH/DELETE 테스트에서 사용
    # 테스트 세션 종료 시 VM 삭제
    Log.i(f"🧹 [Fixture-VM] 테스트 종료: VM 삭제(Cleanup) 시작 (ID: {vm_id})")
    try:
        get_res = api_client.get(f"{api_client.BASE_URL}/compute/virtual_machine/{vm_id}")
        if get_res.status_code == 200 and get_res.json().get("status") != "deleted":
            del_res = api_client.delete(f"{api_client.BASE_URL}/compute/virtual_machine/{vm_id}")
            Log.i(f"🗑️삭제 응답 코드: {del_res.status_code}")
        else:
            Log.i(f"ℹ️ VM이 이미 삭제되었거나 존재하지 않음 (Status: {get_res.status_code})")
    except Exception as e:
        Log.d(f"⚠️ [Fixture-VM] Cleanup 도중 예외 발생: {str(e)}")

@pytest.fixture(scope="function")
def created_vc(api_client):
    payload = compute_vc_payload()
    Log.i("[Fixture-VC] 테스트용 VC 생성 요청 시작")
    response = api_client.post(f"{api_client.BASE_URL}/compute/virtual_cluster", json=payload)
    
    if response.status_code not in [200, 201]:
        pytest.fail(f"VC 생성 실패: {response.status_code}, {response.text}")
    
    vc_id = response.json()["id"]
    Log.i(f"✅ [Fixture-VC] 생성 완료 (ID: {vc_id})")
    yield vc_id  # PATCH/DELETE 테스트에서 사용
    # 테스트 세션 종료 시 VC 삭제
    Log.i(f"🧹 [Fixture-VC] 테스트 종료: VC 삭제(Cleanup)시작 (ID: {vc_id})")
    try:
        res = api_client.get(f"{api_client.BASE_URL}/compute/virtual_cluster/{vc_id}")
        if res.status_code == 200 and res.json().get("status") != "deleted":
            del_res = api_client.delete(f"{api_client.BASE_URL}/compute/virtual_cluster/{vc_id}")
            Log.i(f"🗑️삭제 응답 코드: {del_res.status_code}")
        else:
            Log.i(f"ℹ️ VM이 이미 삭제되었거나 존재하지 않음 (Status: {res.status_code})")
    except Exception as e:
        print(f"이미 삭제된 VC 또는 삭제 실패: {e}")    
        Log.d(f"⚠️ [Fixture-VC] Cleanup 도중 예외 발생: {str(e)}")
