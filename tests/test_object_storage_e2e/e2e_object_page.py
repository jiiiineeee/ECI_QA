from selenium.webdriver.common.by import By
from pages.main_page import MainPage
from utils import locator
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class E2EObjectPage(MainPage):
    def __init__(self, driver):
        super().__init__(driver)

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def click_menu(self, menu_name):
        elements = self.wait_visibility_all_element(locator.MENU_SPAN)
        
        for el in elements:
            if menu_name in el.text:
                self.driver.execute_script("arguments[0].click();", el)
                return
        raise Exception(f"'{menu_name}' 메뉴를 찾지 못했습니다.")

    def go_to_dashboard(self):
        self.click(locator.MENU_OBJECT_STORAGE)
        self.click(locator.MENU_DASHBOARD)

    def verify_url(self, text):
        return self.wait_url_contains(text)
    
    def go_to_bucket_list(self):
        self.click(locator.MENU_OBJECT_STORAGE)
        self.click(locator.MENU_BUCKET)

    def bucket_list_displayed(self):
        return self.verify_url("bucket")
    
    def go_to_user_list(self):
        self.click(locator.MENU_OBJECT_STORAGE)
        self.click(locator.MENU_USER)

    def user_list_displayed(self):
        return self.verify_url("user")
    
    def create_bucket(self, bucket_name):
        btn = self.wait_visibility_element(locator.CREATE_BUCKET_MENU_BTN)
        self.driver.execute_script("arguments[0].click();", btn)
        
        name_input = self.wait_visibility_element(locator.BUCKET_NAME_INPUT)
        name_input.send_keys(bucket_name)
        
        submit_btn = self.wait_visibility_element(locator.SUBMIT_BUCKET_BTN)
        self.driver.execute_script("arguments[0].click();", submit_btn)

    def get_created_bucket_name(self, expected_name): #버킷 생성 후 이름 확인
        self.wait_text_in_element(locator.DETAIL_BUCKET_NAME, expected_name)
        el = self.wait_visibility_element(locator.DETAIL_BUCKET_NAME)
        return el.text.strip()
    
    def edit_bucket_size(self, new_size):
        edit_btn = self.wait_visibility_element(locator.EDIT_BUCKET_BTN)
        self.driver.execute_script("arguments[0].click();", edit_btn)
        
        size_input = self.wait_visibility_element(locator.SIZE_INPUT)
        size_input.click()
        from selenium.webdriver.common.keys import Keys
        size_input.send_keys(Keys.CONTROL + "a")
        size_input.send_keys(Keys.BACKSPACE)
        size_input.send_keys(str(new_size))
        
        save_btn = self.wait_visibility_element(locator.SAVE_BTN)
        self.driver.execute_script("arguments[0].click();", save_btn)

    def is_bucket_size_updated(self, size): #사이즈 수정 검증
        xpath = locator.SPECIFIC_SIZE_TEXT.format(size=size)
        size_locator = (By.XPATH, xpath)
        
        try:
            self.wait_visibility_element(size_locator)
            return True
        except:
            return False
        
    def select_bucket_from_list(self, bucket_name):
        for _ in range(3):
            self.go_to_bucket_list()

            elements = self.wait_visibility_all_element(locator.BUCKET_NAME_IN_LIST)
            
            for el in elements:
                if bucket_name == el.text.strip():
                    self.driver.execute_script("arguments[0].click();", el)
                    return
            
        raise Exception(f"목록에서 '{bucket_name}'을 끝내 찾을 수 없습니다.")

    def verify_bucket_in_list(self, bucket_name): #목록확인
        elements = self.wait_visibility_all_element(locator.USER_NAME_LIST)
        return any(bucket_name == el.text.strip() for el in elements)
    
    def verify_user_in_list(self, user_name):
        elements = self.wait_visibility_all_element(locator.USER_NAME_LIST)
        return any(user_name == el.text.strip() for el in elements)
    
    def delete_bucket(self):
        del_btn = self.wait_visibility_element(locator.DETAIL_DELETE_BTN) #버킷 삭제
        self.driver.execute_script("arguments[0].click();", del_btn)
        
        confirm_btn = self.wait_visibility_element(locator.POPUP_DELETE_CONFIRM_BTN) #확인용 팝업창 삭제
        self.driver.execute_script("arguments[0].click();", confirm_btn)

    def create_user(self, user_name):
        create_btn = self.wait_visibility_element(locator.USER_CREATE_OPEN_BTN)
        self.driver.execute_script("arguments[0].click();", create_btn)
        
        name_input = self.wait_visibility_element(locator.BUCKET_NAME_INPUT)
        name_input.send_keys(user_name)
        
        submit_btn = self.wait_visibility_element(locator.SAVE_BTN)
        self.driver.execute_script("arguments[0].click();", submit_btn)
    
    def edit_user_name(self, new_name):
        edit_btn = self.wait_visibility_element(locator.USER_EDIT_BTN)
        self.driver.execute_script("arguments[0].click();", edit_btn)
    
        name_input = self.wait_visibility_element(locator.BUCKET_NAME_INPUT)
        name_input.send_keys(Keys.CONTROL + "a")
        name_input.send_keys(Keys.BACKSPACE)
        name_input.send_keys(new_name)
        
        save_btn = self.wait_visibility_element(locator.SAVE_BTN) 
        self.driver.execute_script("arguments[0].click();", save_btn)
        
    def delete_user(self):
        detail_del_btn = self.wait_visibility_element(locator.USER_DELETE_OPEN_BTN)
        self.driver.execute_script("arguments[0].click();", detail_del_btn)
        
        popup_del_btn = self.wait_visibility_element(locator.USER_DELETE_CONFIRM_BTN)
        self.driver.execute_script("arguments[0].click();", popup_del_btn)

    def grant_permission(self, bucket_name, permission_type):
        self.wait_visibility_element(locator.GRANT_ADD_OPEN_BTN).click()
        dropdowns = self.wait_visibility_all_element(locator.SELECT_COMBOBOX)

        dropdowns[0].click() # 첫 번째 버킷 선택
        items = self.wait_visibility_all_element(locator.SELECT_LIST_ITEM)
        for item in items:
            if item.text.strip() == bucket_name:
                item.click()
                break
        
        dropdowns[1].click() # 두 번째 권한 선택
        items = self.wait_visibility_all_element(locator.SELECT_LIST_ITEM)
        for item in items:
            if item.text.strip() == permission_type:
                item.click()
                break
    
        self.wait_visibility_element(locator.SAVE_BTN).click()

    def edit_permission(self, new_permission_type):
        self.wait_visibility_element(locator.GRANT_EDIT_BTN).click()

        dropdowns = self.wait_visibility_all_element(locator.SELECT_COMBOBOX)
        dropdowns[1].click()

        items = self.wait_visibility_all_element(locator.SELECT_LIST_ITEM)
        for item in items:
            if item.text.strip() == new_permission_type:
                item.click()
                break

        self.wait_visibility_element(locator.SAVE_BTN).click()

    def select_user_from_list(self, user_name, timeout_sec=30):
        import time
        start_time = time.time()
        
        while time.time() - start_time < timeout_sec:
            try:
                self.driver.refresh()
                user_row_locator = (By.XPATH, f"//tr[contains(., '{user_name}')]")
                row = self.wait_visibility_element(user_row_locator, timeout=5)

                if "활성화" in row.text or "정상" in row.text:
                    name_link = row.find_element(By.XPATH, f".//p[text()='{user_name}']")
                    self.driver.execute_script("arguments[0].click();", name_link)
                    return True
            except:
                pass 
        raise Exception(f"사용자가 활성화되지 않음")
    
    def delete_permission_and_wait(self, bucket_name, user_name):
        self.wait_visibility_element(locator.GRANT_DELETE_ICON).click()
        self.wait_visibility_element(locator.USER_DELETE_CONFIRM_BTN).click()

        deleting_tag = (By.XPATH, "//span[contains(text(), '삭제 중')]")
        permission_row = (By.XPATH, f"//td[contains(., '{bucket_name}')]")
        
        for i in range(3):
            self.go_to_user_list()
            self.select_user_from_list(user_name)
            try:
                WebDriverWait(self.driver, 5).until(EC.invisibility_of_element_located(permission_row))
                return True
            except:
                pass
        raise Exception(f"버킷 권한 삭제 실패")
    
    
    def select_user_from_delete(self, user_name, timeout_sec=30):
        import time
        start_time = time.time()
        
        while time.time() - start_time < timeout_sec:
            try:
                self.go_to_user_list() 
                
                # 2. 이름이 포함된 행 찾기
                user_row_locator = (By.XPATH, f"//tr[contains(., '{user_name}')]")
                row = self.wait_visibility_element(user_row_locator, timeout=5)
                
                # 3. 상태 체크 없이 이름 링크 바로 클릭
                name_link = row.find_element(By.XPATH, f".//p[contains(text(), '{user_name}')]")
                self.driver.execute_script("arguments[0].click();", name_link)
                return True
            except:
                break
        raise Exception(f"클린업을 위한 사용자 '{user_name}'를 찾을 수 없습니다.")
