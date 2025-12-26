import pytest
import requests

BASE_URL = "https://portal.gov.elice.cloud/api/user/resource"


class TestComputeErrorCodes:
    # ----------------------
    # 401 Unauthorized
    # ----------------------
    def test_compute_without_token_401(self):
        """토큰 없이 요청 → 401"""
        res = requests.get(f"{BASE_URL}/compute/virtual_machine")
        print(res.status_code,res.text)
        assert res.status_code == 401
        
    # ----------------------
    # 403 token 만료
    # ----------------------
    def test_compute_expired_token_403(self,api_client):
        """만료된 토큰 요청 → 403"""
        endpoint = f"{api_client.base_url}/compute/virtual_machine"
        
        # 기존 정상 토큰 백업
        original_auth = api_client.headers.get("Authorization")

        # 만료된 가짜 토큰
        expired_token = (
            "uZLn7GBLY5VyLvmRGeHbxTNoM4Ud-ErFLWKTMlW5a4dQ"
        )

        try:
            api_client.headers.update({"Authorization": f"Bearer {expired_token}"})

            response = api_client.get(endpoint)

            # 403 Unauthorized가 오면 성공
            if response.status_code == 403:
                print(f"\n403 응답을 확인했습니다.")
            elif response.status_code == 200:
                pytest.fail("만료된 토큰으로 접근했는데 200 OK가 반환되었습니다.")
            else:
                pytest.fail(f"예상치 못한 응답 코드: {response.status_code} (내용: {response.text})")

        finally:
            # 헤더 복구
            api_client.headers.update({"Authorization": original_auth})

    # ----------------------
    # 404 Not Found
    # ----------------------
    def test_compute_not_found_404(self, api_client):
        """존재하지 않는 endpoint에서 존재하지 않는 VM 조회 → 404"""
        fake_vm_id = "00000000-0000-0000-0000-000000000000"
        res = api_client.get(f"{api_client.base_url}/compute/{fake_vm_id}")
        print(res.status_code,res.text)
        assert res.status_code == 404
        
    # ----------------------- 
    # 409 conflict
    # -----------------------
    def test_compute_conflict_409(self, api_client):
        """인스턴스 할당량 초과시키기 → 409"""
        payload = {
            "name":"team1-vm-409test",
            "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "instance_type_id":"4c08f395-0679-4abc-a38d-ca108c0e1a42",
            "always_on":False,
            "dr":False,
            "username":"gooreumi",
            "password":"VMcreateteam1",
            "on_init_script":""
        }

        created_vm_ids = []

        # 최대 3번 생성시도(각 인스턴스 할당량이 최대 2개까지임)
        for i in range(3):
            res = api_client.post(f"{api_client.base_url}/compute/virtual_machine", json=payload)
            print(f"409 vm 테스트 시도 {i+1}: status={res.status_code}, text={res.text}")

            if res.status_code == 409:
                print(f"409 발생, 더 이상 생성 안함 (시도 {i+1})")
                break

            assert res.status_code in [200, 201], f"VM 생성 실패: {res.status_code}"
            vm_id = res.json()["id"]
            created_vm_ids.append(vm_id)

        # 생성한 테스트용vm 삭제
        for vm_id in created_vm_ids:
            try:
                api_client.delete(f"{api_client.base_url}/compute/virtual_machine/{vm_id}")
                print(f"cleanup 완료: {vm_id}")
            except Exception as e:
                print(f"cleanup 실패(409 VM 테스트): {e}")

    # ----------------------
    # 422 Unprocessable Entity 필수 필드 누락
    # ----------------------
    def test_compute_unprocessable_entity_422(self, api_client):
        """필수 필드 누락 VM 생성요청 → 422"""
        payload = {
            "name": "team1-vm-422test",
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "instance_type_id": "ebd06725-a089-4cf8-a0d1-cc7f50b94d17"
        }

        # 첫 번째 생성
        res1 = api_client.post(
            f"{api_client.base_url}/compute/virtual_machine",
            json=payload
        )
        print(res1.status_code,res1.text)
        assert res1.status_code == 422
        
        
    def test_compute_vc_422(self,api_client):
        """필수 필드 누락 VC 생성요청 → 422"""
        payload = {
            "name": "team1-vc-422test"
        }

        # 첫 번째 생성
        res1 = api_client.post(
            f"{api_client.base_url}/compute/virtual_cluster",
            json=payload
        )
        print(res1.status_code,res1.text)
        assert res1.status_code == 422