from selenium.webdriver.common.by import By
from tests.test_object_storage_e2e.E2E_object_page import E2EObjectPage
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from utils import locator
import pytest
import time

class TestUserGrantE2E:
    grant_bucket = "grant-bucket2"
    grant_user = "grant-user2"
        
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
        self.e2e_page.select_bucket_from_list(self.grant_user) # 권한부여
        self.e2e_page.grant_permission(self.grant_bucket, "읽기/쓰기")

       # --- 권한 수정 ---
        self.e2e_page.edit_permission("읽기 전용")
        is_visible = self.e2e_page.wait_visibility_element((By.XPATH, "//td[contains(., '읽기 전용')]"))
        assert is_visible is not None

    def test_os012_delete_permission_and_user(self):
        self.e2e_page.go_to_user_list()
        self.e2e_page.select_bucket_from_list(self.grant_user)

        # 2. 권한 삭제 및 데이터 정리 대기
        self.e2e_page.delete_permission_and_wait(self.grant_bucket)

        is_success = False
        for i in range(3):
            try:  
                self.wait_visibility_element(locator.USER_DELETE_OPEN_BTN).click()     
                self.e2e_page.go_to_user_list()
                user_loc = (By.XPATH, f"//td[contains(., '{self.grant_user}')]")
                WebDriverWait(self.driver, 5).until(EC.invisibility_of_element_located(user_loc))
                
                is_success = True
                break
                
            except Exception:
                self.driver.refresh() 
                # self.e2e_page.select_user_from_list(target_user)
        assert is_success == True, "권한 삭제 후 사용자 삭제를 3회 시도했으나 실패했습니다."

        self.e2e_page.go_to_bucket_list()
        is_bucket_deleted = False

        for i in range(3):
            try:
                self.e2e_page.select_bucket_from_list(self.grant_bucket)
                self.e2e_page.delete_bucket()
                
                self.e2e_page.go_to_bucket_list()
                bucket_loc = (By.XPATH, f"//td[contains(., '{self.grant_bucket}')]")
                WebDriverWait(self.driver, 5).until(EC.invisibility_of_element_located(bucket_loc))
                
                is_bucket_deleted = True
                break
            except:
                print(f"⏳ 버킷 삭제 재시도 중... ({i+1}/3)")
                self.driver.refresh()
        assert is_bucket_deleted, "버킷 삭제 실패"
   