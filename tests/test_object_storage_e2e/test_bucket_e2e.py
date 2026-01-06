import pytest
from tests.test_object_storage_e2e.e2e_object_page import E2EObjectPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from utils.logger import Log

class TestBucketE2E:
    test_name = "t1-bucket"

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

        is_deleted = False
        bucket_locator = (By.XPATH, f"//td[contains(., '{self.test_name}')]")
   
        for i in range(3):
            try:
                WebDriverWait(self.driver, 10).until(
                    EC.invisibility_of_element_located(bucket_locator)
                )
                is_deleted = True
                break
            except:
                self.driver.refresh()

        assert is_deleted, f"버킷 '{self.test_name}'"