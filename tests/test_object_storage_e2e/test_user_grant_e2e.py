from selenium.webdriver.common.by import By
from tests.test_object_storage_e2e.E2E_object_page import E2EObjectPage
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from utils import locator
import pytest
import time

class TestUserGrantE2E:
    grant_bucket = "grant-bucket12"
    grant_user = "grant-user12"
        
    @pytest.fixture(autouse=True)
    def setup(self, browser_open):
        self.driver = browser_open
        self.e2e_page = E2EObjectPage(self.driver)

    def test_os010_grant_permission_and_change(self):
        self.e2e_page.go_to_bucket_list()
        self.e2e_page.create_bucket(self.grant_bucket)
        time.sleep(1) #없으면 사용자 생성으로 넘어가기전에 꼬임
    
        self.e2e_page.go_to_user_list()
        self.e2e_page.wait_visibility_element(locator.USER_CREATE_OPEN_BTN)
        self.e2e_page.create_user(self.grant_user)
        time.sleep(1) #활성화 시간걸림
        
        self.e2e_page.go_to_user_list() 
        self.e2e_page.select_user_from_list(self.grant_user) # 권한부여
        self.e2e_page.grant_permission(self.grant_bucket, "읽기/쓰기")

    def test_os011_grant_permission_edit(self):
        self.e2e_page.go_to_user_list()
        self.e2e_page.select_user_from_list(self.grant_user)

        self.e2e_page.edit_permission("읽기 전용")
        is_updated = self.e2e_page.wait_visibility_element((By.XPATH, "//*[contains(text(), '생성') or contains(text(), '성공')]"))
        assert is_updated is not None, "권한수정실패"

    def test_os012_delete_permission_and_user(self):
        self.e2e_page.go_to_user_list()
        self.e2e_page.select_user_from_list(self.grant_user)

        self.e2e_page.delete_permission_and_wait(self.grant_bucket)

        success_msg_locator = (By.XPATH, f"//*[contains(text(), '성공') and contains(text(), '삭제')]")
        
        try:
            self.wait_visibility_element(success_msg_locator, timeout=5)
            permission_row = (By.XPATH, f"//td[contains(., '{self.grant_bucket}')]")
            return WebDriverWait(self.driver, 5).until(EC.invisibility_of_element_located(permission_row))
        except:
            return False

    def test_os012_all_cleanup_integrated(self):
        time.sleep(3) #권한 삭제되는게 오래걸림

        self.e2e_page.select_user_from_list(self.grant_user) #사용자 삭제
        self.e2e_page.delete_user()
        self.e2e_page.go_to_user_list()
        is_deleted = False
        for i in range(3):
            try:
                user_locator = (By.ID, f"user-{self.grant_user}")
                
                WebDriverWait(self.driver, 3).until(EC.invisibility_of_element_located(user_locator))
                is_deleted = True
                break 
            except:
                self.driver.refresh()
        assert is_deleted == True, f"사용자 삭제 실패"

        self.e2e_page.go_to_bucket_list() # 버킷 삭제
        self.e2e_page.select_bucket_from_list(self.grant_bucket)
        self.e2e_page.delete_bucket()

        is_deleted = False
        for i in range(3):
            self.driver.refresh()
            bucket_locator = (By.XPATH, f"//td[contains(., '{self.grant_bucket}')]")
    
            WebDriverWait(self.driver, 3).until(EC.invisibility_of_element_located(bucket_locator))
            is_deleted = True

        assert is_deleted == True, f"버킷 '{self.grant_bucket}' 삭제 실패 (목록에 여전히 남아있음)"

        tests_object_storage