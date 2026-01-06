import pytest
import logging
from config.logging_config import setup_logger

# 대시보드 전용 로거 설정
dash_logger = setup_logger("COM_DASHBOARD_TEST")

class TestComputeDashboard:
    def test_get_com_dashboard(self, api_client):
        dash_logger.info("▶ [DASHBOARD] VM 상태 통계 검증 시작")
        
        vm_endpoint = f"{api_client.BASE_URL}/compute/virtual_machine"
        res = api_client.get(vm_endpoint)
        
        assert res.status_code == 200
        
        try:
            vms = res.json()
        except ValueError:
            dash_logger.error("❌ 대시보드 데이터 파싱 실패: JSON 형식이 아님")
            pytest.fail("Response body is not valid JSON")
            
        total = len(vms)
        dash_logger.info(f"   조회된 전체 VM 수(삭제 포함): {total}개")
        assert isinstance(vms, list)

        active = 0
        wait = 0
        process = 0
        deleted_count = 0

        for vm in vms:
            status = vm.get("status")
            if status == "deleted":
                deleted_count += 1
                continue
            elif status == "idle":
                active += 1
            elif status in ["allocated", "prepared"]:
                wait += 1
            elif status in ["started", "terminating"]:
                process += 1
            else:
                dash_logger.error(f"❌ 정의되지 않은 상태값 발견: {status} (VM ID: {vm.get('id')})")
                pytest.fail(f"Unknown VM status: {status}")

        # 통계 로그 출력 (이게 있으면 대시보드 검증이 쉬워져요!)
        dash_logger.info("--- Dashboard Statistics ---")
        dash_logger.info(f"   🟢 Active (Idle): {active}")
        dash_logger.info(f"   🟡 Wait (Allocated/Prepared): {wait}")
        dash_logger.info(f"   🔵 Process (Started/Terminating): {process}")
        dash_logger.info(f"   ⚪ Deleted (Ignored): {deleted_count}")
        dash_logger.info("----------------------------")

        # 검증: 합계 계산 (deleted 제외한 수치들 합이 전체 수에서 deleted를 뺀 값과 같은지)
        current_total = active + wait + process
        expected_total = total - deleted_count
        
        dash_logger.info(f"   검증: 실측 합계({current_total}) vs 기대 합계({expected_total})")
        
        assert current_total == expected_total, f"수량 불일치! 실측:{current_total}, 기대:{expected_total}"
        dash_logger.info("✅ 대시보드 상태별 수량 검증 완료")