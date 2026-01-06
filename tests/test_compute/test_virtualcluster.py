import pytest
import logging
from config.logging_config import setup_logger
from data.compute_payloads import compute_patch_name

# VC 테스트 전용 로거 설정
vc_logger = setup_logger("VC_TEST")

class TestVirtualCluster:
    def test_post_vc(self, api_client, created_vc):
        vc_id = created_vc
        vc_logger.info(f"▶ [CREATE] VC 생성 검증 시작 (ID: {vc_id})")
        
        assert vc_id is not None, f"VC 생성 실패: ID가 None임"
        
        endpoint = f"{api_client.BASE_URL}/compute/virtual_cluster/{vc_id}"
        res = api_client.get(endpoint)
        
        assert res.status_code == 200, f"생성 후 VC 조회 실패: {res.text}"
        
        try:
            vc_detail = res.json()
            vc_logger.info(f"조회 성공: Name={vc_detail.get('name')}, Status={vc_detail.get('status')}")
        except ValueError:
            vc_logger.error("❌ 응답 데이터가 유효한 JSON 형식이 아닙니다.")
            pytest.fail("GET response is not valid JSON after POST")
            
        assert vc_detail.get("id") == vc_id
        vc_logger.info("✅ VC 생성 및 ID 일치 확인 완료")
    
    def test_get_vc_list(self, api_client):
        vc_logger.info("▶ [LIST] VC 목록 조회 테스트 시작")
        endpoint = f"{api_client.BASE_URL}/compute/virtual_cluster"
        response = api_client.get(endpoint)
        
        assert response.status_code == 200
        
        try:
            vc_list = response.json()
            vc_logger.info(f"✅ 목록 조회 성공: 현재 총 {len(vc_list)}개의 VC 리스트 수신")
        except ValueError:
            vc_logger.error("❌ 목록 조회 응답 파싱 실패")
            pytest.fail("Response body is not valid JSON")
            
        assert isinstance(vc_list, list)

    def test_get_vc(self, api_client, created_vc):
        vc_logger.info(f"▶ [GET] VC 단건 상세 조회 (ID: {created_vc})")
        endpoint = f"{api_client.BASE_URL}/compute/virtual_cluster/{created_vc}"
        response = api_client.get(endpoint)
        
        assert response.status_code == 200
        vc_detail = response.json()
        
        vc_logger.info(f"✅ VC 상세 정보 확인 완료 (Name: {vc_detail.get('name')})")
        assert vc_detail["id"] == created_vc
    
    def test_patch_vc(self, api_client, created_vc):
        vc_id = created_vc
        vc_logger.info(f"▶ [PATCH] VC 정보 수정 테스트 시작 (ID: {vc_id})")
        
        endpoint = f"{api_client.BASE_URL}/compute/virtual_cluster/{vc_id}"
        payload = compute_patch_name("team01-vc-updated")
        
        response = api_client.patch(endpoint, json=payload)
        vc_logger.info(f"   PATCH 요청 발송 -> 상태 코드: {response.status_code}")
        assert response.status_code in [200, 204]
        
        # 실제 반영 확인
        get_res = api_client.get(endpoint)
        vc_detail = get_res.json()
        vc_logger.info(f"수정 결과 확인: Expected Name='{payload['name']}', Actual Name='{vc_detail.get('name')}'")
        
        assert vc_detail.get("name") == payload["name"]
        vc_logger.info("✅ VC 이름 수정 검증 성공")
   
    def test_delete_vc(self, api_client, created_vc):
        vc_id = created_vc
        vc_logger.info(f"▶ [DELETE] VC 삭제 테스트 시작 (ID: {vc_id})")
        
        endpoint = f"{api_client.BASE_URL}/compute/virtual_cluster/{vc_id}"
        response = api_client.delete(endpoint)
        vc_logger.info(f"삭제 요청 결과 상태 코드: {response.status_code}")
        
        assert response.status_code in [200, 202, 204]
        
        # 삭제 후 상태 확인
        get_res = api_client.get(endpoint)
        vc_logger.info(f"삭제 후 조회 응답 코드: {get_res.status_code}")
        
        assert get_res.status_code in [404, 410, 200]
        
        if get_res.status_code == 200:
            body = get_res.json()
            status = body.get("status")
            vc_logger.info(f"Soft Delete 확인: 리소스 존재하나 상태는 '{status}'")
            assert status == "deleted"
        else:
            vc_logger.info("Hard Delete 확인: 리소스가 서버에서 완전히 제거됨")
            
        vc_logger.info(f"✅ VC 삭제 검증 완료 (ID: {vc_id}")