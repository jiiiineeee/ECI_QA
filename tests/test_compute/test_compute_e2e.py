import pytest
from pages.compute_page import ComputePage
from config.logging_config import setup_logger

ui_logger = setup_logger("COMPUTE_E2E_TEST")

class TestComputeE2E:
    def test_com_dashboard_e2e(self,browser_open):
        compute_page = ComputePage(browser_open)
        compute_page.open_compute_dashboard()
        assert compute_page.compute_dashboard_loaded(),"compute-dashboard 조회실패"
        
    def test_com_vm_crud_e2e(self,browser_open):
        ui_logger.info("🚀 [E2E] Virtual Machine CRUD 시나리오 시작")
        compute_page = ComputePage(browser_open)
        try:
            ui_logger.info("[STEP1] VM 생성 페이지 이동 및 데이터 입력")
            compute_page.open_compute_vm()
            vm_create = compute_page.create_vm()
            assert vm_create.is_displayed(),"vm생성실패"
            ui_logger.info("✅ VM 생성 성공")
        except Exception as e:
            ui_logger.critical(f"❌ VM E2E 시나리오 중 중단됨: {str(e)}")
            pytest.fail(f"vm생성실패:{e}")
        ui_logger.info("[STEP2] VM 목록 재조회 및 리스트 확인")
        compute_page.open_compute_vm()
        assert compute_page.read_vm(),f"vm조회실패"
        ui_logger.info("✅ VM 목록 내 정상 조회 확인")
        ui_logger.info("[STEP3] VM 정보 수정 시도")
        vm_update = compute_page.update_vm()
        assert "update" in vm_update,"vm수정실패"
        ui_logger.info(f"✅ VM 수정 성공 (응답: {vm_update})")
        ui_logger.info(f"[STEP4] VM 삭제 시도")
        vm_delete = compute_page.delete_vm()
        assert vm_delete is True,"vm삭제실패"
        ui_logger.info("✅ VM 삭제 프로세스 완료")
            
    def test_com_vc_crud_e2e(self,browser_open):
        ui_logger.info("🚀 [E2E] Virtual Cluster CRUD 시나리오 시작")
        compute_page = ComputePage(browser_open)
        ui_logger.info("[STEP1] VC 생성 프로세스 시작")
        compute_page.open_compute_vc()
        vc_create = compute_page.create_compute_vc()
        assert vc_create is True,"vc생성실패"
        ui_logger.info("✅ VC 생성 성공 확인")
        ui_logger.info("[STEP2] VC 목록 로딩 및 확인")
        compute_page.open_compute_vc()
        assert compute_page.read_compute_vc(),f"vc조회실패"
        ui_logger.info("✅ VC 목록 정상 로딩 확인")
        ui_logger.info("[STEP3] VC 이름/설정 수정")
        vc_update = compute_page.update_compute_vc()
        assert "update" in vc_update,"vc수정실패"
        ui_logger.info(f"✅ VC 수정 성공 (결과: {vc_update})")
        ui_logger.info("[STEP4] VC 삭제 및 정리")
        vc_delete = compute_page.delete_compute_vc()
        assert vc_delete is True,"vc삭제실패"
        ui_logger.info("✅ VC 삭제 시나리오 종료")
