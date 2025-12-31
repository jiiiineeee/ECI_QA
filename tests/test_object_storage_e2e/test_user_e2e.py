import pytest
from tests.test_object_storage_e2e.E2E_object_page import E2EObjectPage
from utils import locator
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By

class TestUserE2E:
    test_user = "t1user20261"

    @pytest.fixture(autouse=True)
    def setup(self, browser_open):
        self.driver = browser_open
        self.e2e_page = E2EObjectPage(self.driver)
        self.e2e_page.go_to_user_list()

    def test_os007_create_user(self):
        self.e2e_page.create_user(self.test_user)
        self.e2e_page.click_menu("사용자")
        
        self.driver.refresh()
        is_exist = self.e2e_page.verify_bucket_in_list(self.test_user)
        
        assert is_exist == True, f"사용자 {self.test_user} 없음"

    def test_os008_edit_user(self):
        changed_name = f"{self.test_user}-change"

        self.e2e_page.select_bucket_from_list(self.test_user)
        self.e2e_page.edit_user_name(changed_name)

        WebDriverWait(self.driver, 10).until(
            EC.text_to_be_present_in_element(locator.DETAIL_BUCKET_NAME, changed_name)
        )
        actual_name = self.e2e_page.wait_visibility_element(locator.DETAIL_BUCKET_NAME).text.strip()
        assert actual_name == changed_name, f"이름 수정 실패"

    def test_os009_delete_user(self):
        target_name = f"{self.test_user}-change"

        self.e2e_page.select_bucket_from_list(target_name)
        self.e2e_page.delete_user()

        self.e2e_page.go_to_user_list()
        is_deleted = False
        for i in range(3):
            try:
                user_locator = (By.ID, f"user-{target_name}")
                
                WebDriverWait(self.driver, 3).until(EC.invisibility_of_element_located(user_locator))
                is_deleted = True
                break 
            except:
                self.driver.refresh()

        assert is_deleted == True, f"사용자 삭제 실패"