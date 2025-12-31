import pytest
from tests.test_object_storage_e2e.E2E_object_page import E2EObjectPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
import time

class TestBucketE2E:
    test_name = "team1-bucket11"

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
        for i in range(5):
            self.e2e_page.go_to_bucket_list() # 목록 갱신 (메뉴 클릭)
            
            try:
                WebDriverWait(self.driver, 3).until(EC.invisibility_of_element_located(bucket_locator))
                is_deleted = True
                break 
            except:
                time.sleep(1) # 서버 처리를 위한 아주 짧은 여유

        assert is_deleted == True, f"버킷 '{self.test_name}' 삭제 실패 (목록에 여전히 남아있음)"