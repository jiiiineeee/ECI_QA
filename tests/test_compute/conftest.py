import pytest
from config.logging_config import setup_logger
from data.compute_payloads import (
    compute_vm_payload,
    compute_vc_payload
    )

com_conf_logger = setup_logger("COM_CONFTEST")

#----------Fixture----------
@pytest.fixture(scope="function")
def created_vm(api_client):
    payload = compute_vm_payload()
    response = api_client.post(f"{api_client.BASE_URL}/compute/virtual_machine", json=payload)
    
    if response.status_code not in [200, 201]:
        pytest.fail(f"VM 생성 실패: {response.status_code}, {response.text}")
    
    vm_id = response.json()["id"]
    yield vm_id  # PATCH/DELETE 테스트에서 사용
    # 테스트 세션 종료 시 VM 삭제
    try:
        get_res = api_client.get(f"{api_client.BASE_URL}/compute/virtual_machine/{vm_id}")
        if get_res.status_code == 200 and get_res.json().get("status") != "deleted":
            api_client.delete(f"{api_client.BASE_URL}/compute/virtual_machine/{vm_id}")
    except Exception as e:
        print(f"이미 삭제된 VM 또는 삭제 실패: {e}")

@pytest.fixture(scope="function")
def created_vc(api_client):
    payload = compute_vc_payload()
    response = api_client.post(f"{api_client.BASE_URL}/compute/virtual_cluster", json=payload)
    
    if response.status_code not in [200, 201]:
        pytest.fail(f"VC 생성 실패: {response.status_code}, {response.text}")
    
    vc_id = response.json()["id"]
    yield vc_id  # PATCH/DELETE 테스트에서 사용
    # 테스트 세션 종료 시 VM 삭제
    try:
        res = api_client.get(f"{api_client.BASE_URL}/compute/virtual_cluster/{vc_id}")
        if res.status_code == 200 and res.json().get("status") != "deleted":
            api_client.delete(f"{api_client.BASE_URL}/compute/virtual_cluster/{vc_id}")
    except Exception as e:
        print(f"이미 삭제된 VC 또는 삭제 실패: {e}")
        
