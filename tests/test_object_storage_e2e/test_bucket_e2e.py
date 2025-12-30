import pytest
from tests.test_object_storage_e2e.E2E_object_page import E2EObjectPage
import time

class TestBucketE2E:
    test_name = "team1-bucket-111"

    @pytest.fixture(autouse=True)
    def setup(self, browser_open): # 테스트 시작 전 항상 버킷 목록 페이지로 이동
        self.driver = browser_open
        self.e2e_page = E2EObjectPage(self.driver)
        
        self.e2e_page.go_to_bucket_list()

    def test_os003_create_bucket(self): # 버킷생성
        self.e2e_page.create_bucket(self.test_name)
        
        created_name = self.e2e_page.get_created_bucket_name(self.test_name)
        assert created_name == self.test_name

    def test_os004_edit_bucket(self): # 버킷수정
        target_size = 30
 
        self.e2e_page.select_bucket_from_list(self.test_name)
        self.e2e_page.edit_bucket_size(target_size)

        is_updated = self.e2e_page.is_bucket_size_updated(target_size)
        
        assert is_updated == True, f"화면에 {target_size} GB가 나타나지 않았습니다."

    def test_os005_delete_bucket(self): # 버킷삭제
        self.e2e_page.select_bucket_from_list(self.test_name)
        self.e2e_page.delete_bucket()

        time.sleep(1.5) # 목록에서 삭제되는데 시간필요
        self.driver.refresh()
    
        is_exist = self.e2e_page.verify_bucket_in_list(self.test_name)
        
        assert is_exist == False, f"버킷 '{self.test_name}'이 삭제되지 않고 목록에 남아있습니다."