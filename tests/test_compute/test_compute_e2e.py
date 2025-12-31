import pytest
from pages.compute_page import ComputePage

class TestComputeE2E:
    def test_com_dashboard_e2e(self,browser_open):
        compute_page = ComputePage(browser_open)
        compute_page.open_compute_dashboard()
        assert compute_page.compute_dashboard_loaded(),"compute-dashboard 조회실패"
        
    def test_com_vm_crud_e2e(self,browser_open):
        compute_page = ComputePage(browser_open)
        try:
            compute_page.open_compute_vm()
            vm_create = compute_page.create_vm()
            assert vm_create.is_displayed(),"vm생성실패"
        except Exception as e:
            pytest.fail(f"vm생성실패:{e}")
        compute_page.open_compute_vm()
        assert compute_page.read_vm(),f"vm조회실패"
        vm_update = compute_page.update_vm()
        assert "update" in vm_update,"vm수정실패"
        vm_delete = compute_page.delete_vm()
        assert vm_delete is True,"vm삭제실패"
            
    def test_com_vc_crud_e2e(self,browser_open):
        compute_page = ComputePage(browser_open)
        compute_page.open_compute_vc()
        vc_create = compute_page.create_compute_vc()
        assert vc_create is True,"vm생성실패"
        compute_page.open_compute_vc()
        assert compute_page.read_compute_vc(),f"vc조회실패"
        vc_update = compute_page.update_compute_vc()
        assert "update" in vc_update,"vc수정실패"
        vc_delete = compute_page.delete_compute_vc()
        assert vc_delete is True,"vc삭제실패"

