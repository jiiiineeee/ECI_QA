import pytest
from tests.test_object_storage_e2e.e2e_object_page import E2EObjectPage
from utils import locator
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from utils.logger import Log

class TestUserE2E:
    test_user = "t1-user"

    @pytest.fixture(autouse=True)
    def setup(self, browser_open):
        self.driver = browser_open
        self.e2e_page = E2EObjectPage(self.driver)
        self.e2e_page.go_to_user_list()

    def test_os007_create_user(self):
        self.e2e_page.go_to_user_list()
        self.e2e_page.create_user(self.test_user)
        self.e2e_page.wait_visibility_element(locator.USER_CREATE_OPEN_BTN)
        
        user_locator = (By.XPATH, f"//p[contains(text(), '{self.test_user}')]")
    
        try:  # 이 줄에서 사용자가 나타날 때까지 기다립니다.
            self.e2e_page.wait_visibility_element(user_locator, timeout=10)
            is_exist = True
        except:
            is_exist = self.e2e_page.verify_user_in_list(self.test_user)
            
        assert is_exist == True, f"사용자 {self.test_user} 생성 확인 실패"

    def test_os008_edit_user(self):
        changed_name = f"{self.test_user}-change"

        self.e2e_page.select_user_from_list(self.test_user)
        self.e2e_page.edit_user_name(changed_name)

        WebDriverWait(self.driver, 10).until(
            EC.text_to_be_present_in_element(locator.DETAIL_BUCKET_NAME, changed_name)
        )
        actual_name = self.e2e_page.wait_visibility_element(locator.DETAIL_BUCKET_NAME).text.strip()
        assert actual_name == changed_name, f"이름 수정 실패"

    def test_os009_delete_user(self):
        target_name = f"{self.test_user}-change"

        self.e2e_page.select_user_from_list(target_name)
        self.e2e_page.delete_user()

        self.e2e_page.go_to_user_list()
        try:
            # '삭제'라는 단어가 포함된 메시지가 뜰 때까지 대기
            msg_locator = (By.XPATH, "//*[contains(text(), '삭제') or contains(text(), '성공')]")
            WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located(msg_locator))
            is_deleted = True
        except:
            # 팝업을 못 잡았을 경우에만 마지막으로 리스트 확인
            self.e2e_page.go_to_user_list()
            user_xpath = (By.XPATH, f"//td[contains(., '{target_name}')]")
            is_deleted = WebDriverWait(self.driver, 5).until(EC.invisibility_of_element_located(user_xpath))

        assert is_deleted == True, f"사용자 삭제 실패"