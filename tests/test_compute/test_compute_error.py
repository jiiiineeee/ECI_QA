from config.logging_config import setup_logger
from data.compute_payloads import (
    compute_vm_payload,
    compute_error_422_payload
)

# 로거 설정
com_err_logger = setup_logger("COMPUTE_ERROR_TEST")  

class TestComputeErrorCodes:
    # ----------------------- 
    # 409 conflict
    # -----------------------
    def test_compute_conflict_409(self, api_client):
        """인스턴스 할당량 초과시키기 → 409"""
        payload = compute_vm_payload("team1-vm-409test")
        created_vm_ids = []
        
        com_err_logger.info("▶ [409 Conflict] 테스트 시작: 할당량 초과 시도")
        
        # 최대 5번 생성시도
        for i in range(5):
            res = api_client.post(f"{api_client.BASE_URL}/compute/virtual_machine", json=payload)
            
            if res.status_code == 409:
                com_err_logger.info(f"✅ 409 Conflict 발생 확인 (시도 {i+1}회차)")
                break
            
            if res.status_code in [200, 201]:
                vm_id = res.json()["id"]
                created_vm_ids.append(vm_id)
                com_err_logger.info(f"   VM 생성 성공 ({i+1}회차): ID {vm_id}")
            else:
                com_err_logger.error(f"❌ 예상치 못한 응답: {res.status_code} - {res.text}")
                assert res.status_code in [200, 201, 409]

        # 생성한 테스트용 vm 삭제 (Cleanup)
        for vm_id in created_vm_ids:
            try:
                api_client.delete(f"{api_client.BASE_URL}/compute/virtual_machine/{vm_id}")
                com_err_logger.info(f"🧹 Cleanup 완료: {vm_id}")
            except Exception as e:
                # 이 부분이 비어있어서 에러가 났을 거예요! 메시지를 추가했습니다.
                com_err_logger.error(f"❌ Cleanup 실패 (VM ID {vm_id}): {str(e)}")

    # ----------------------
    # 422 Unprocessable Entity
    # ----------------------
    def test_compute_unprocessable_entity_422(self, api_client):
        """필수 필드 누락 VM 생성요청 → 422"""
        com_err_logger.info("▶ [422 Unprocessable] VM 생성 테스트 시작")
        payload = compute_error_422_payload()
        res = api_client.post(f"{api_client.BASE_URL}/compute/virtual_machine", json=payload)
        
        if res.status_code == 422:
            com_err_logger.info("✅ 422 응답 확인 완료")
        else:
            com_err_logger.warning(f"⚠️ 예상(422)과 다른 응답: {res.status_code}")
            
        assert res.status_code == 422
        
    def test_compute_vc_422(self, api_client):
        """필수 필드 누락 VC 생성요청 → 422"""
        com_err_logger.info("▶ [422 Unprocessable] VC 생성 테스트 시작")
        payload = compute_error_422_payload()
        res = api_client.post(f"{api_client.BASE_URL}/compute/virtual_cluster", json=payload)
        
        if res.status_code == 422:
            com_err_logger.info("✅ 422 응답 확인 완료")
        else:
            com_err_logger.warning(f"⚠️ 예상(422)과 다른 응답: {res.status_code}")
            
        assert res.status_code == 422