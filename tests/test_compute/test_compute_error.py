import pytest
import requests
from data.compute_payloads import (
    compute_vm_payload,
    compute_error_422_payload
)


class TestComputeErrorCodes:        
    # ----------------------- 
    # 409 conflict
    # -----------------------
    def test_compute_conflict_409(self, api_client):
        """인스턴스 할당량 초과시키기 → 409"""
        payload = compute_vm_payload("team1-vm-409test")
        created_vm_ids = []

        # 최대 5번 생성시도(각 인스턴스 할당량이 최대 5개까지임)
        for i in range(5):
            res = api_client.post(f"{api_client.base_url}/compute/virtual_machine", json=payload)
            # print(f"409 vm 테스트 시도 {i+1}: status={res.status_code}, text={res.text}")

            if res.status_code == 409:
                # print(f"409 발생, 더 이상 생성 안함 (시도 {i+1})")
                break

            assert res.status_code in [200, 201], f"VM 생성 실패: {res.status_code}"
            vm_id = res.json()["id"]
            created_vm_ids.append(vm_id)

        # 생성한 테스트용vm 삭제
        for vm_id in created_vm_ids:
            try:
                api_client.delete(f"{api_client.base_url}/compute/virtual_machine/{vm_id}")
                # print(f"cleanup 완료: {vm_id}")
            except Exception as e:
                print(f"cleanup 실패(409 VM 테스트): {e}")

    # ----------------------
    # 422 Unprocessable Entity 필수 필드 누락
    # ----------------------
    def test_compute_unprocessable_entity_422(self, api_client):
        """필수 필드 누락 VM 생성요청 → 422"""
        payload = compute_error_422_payload()

        # 첫 번째 생성
        res1 = api_client.post(
            f"{api_client.base_url}/compute/virtual_machine",
            json=payload
        )
        assert res1.status_code == 422
        
        
    def test_compute_vc_422(self,api_client):
        """필수 필드 누락 VC 생성요청 → 422"""
        payload = compute_error_422_payload()

        # 첫 번째 생성
        res1 = api_client.post(
            f"{api_client.base_url}/compute/virtual_cluster",
            json=payload
        )
        assert res1.status_code == 422