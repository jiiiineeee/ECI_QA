import pytest
import requests
import os
import time
from pages.main_page import MainPage

class TestBucket:
    @pytest.fixture(autouse=True)
    def setup(self, browser_open):
        self.driver = browser_open
        self.main = MainPage(self.driver)

    def test_create_bucket_simple(self):

        assert self.main.page_load(), "메인 페이지 로딩 및 토큰 추출 실패"

        token_file = os.path.join('data', 'accessTokenValue.txt')
        
        with open(token_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            token = lines[1].strip() if len(lines) > 1 else ""

        assert token, "토큰 값이 비어 있습니다."

        # 버킷 생성 API 요청
        url = "https://portal.gov.elice.cloud/api/user/resource/storage/object_storage"
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }
        
        # 기존 번호를 읽어오기 (파일이 없으면 0부터 시작)
        num_file = os.path.join('data', 'bucket_number.txt')
        current_num = int(open(num_file, 'r').read()) if os.path.exists(num_file) else 0

        # 다음 번호로 이름 짓기
        bucket_name = f"Team1-bucket{current_num + 1:02d}"

        # 사용한 번호 저장하기
        with open(num_file, 'w') as f: f.write(str(current_num + 1))
        
        payload = {
            "name": bucket_name,
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "size_gib": 10,
            "tags": {}
        }

        # 요청 및 검증
        response = requests.post(url, json=payload, headers=headers)

        assert response.status_code in [200, 201], f"생성 실패: {response.status_code} - {response.text}"
        
        print(f"응답 데이터: {response.json()}")