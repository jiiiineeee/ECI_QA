from selenium.webdriver.common.by import By
from selenium import webdriver
from utils import locator
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage
from utils import locator
import requests
import os
from selenium.webdriver.support import expected_conditions as EC
import utils.locator
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
from pages.base_page import BasePage
from utils import locator
import time


class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
    
    def get_auth_token(self):
        """브라우저에서 토큰을 추출하여 문자열로 반환"""
        auth_token_value = self.driver.execute_script("return window.localStorage.getItem('accessToken');")
        return str(auth_token_value)
    
    def page_load(self):
        try:
            self.wait_visibility_element(locator.PROFILE_BTN)
            
            return True
        except Exception as e:
            print(f"메인 페이지 로드 실패 (Timeout): {e}")
            return False
        
    # --- 유틸리티 및 공통 ---
    def get_auth_token(self):
        return str(self.driver.execute_script("return window.localStorage.getItem('accessToken');"))

    def wait_clickable(self, loc, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(loc))

    def wait_visibility_element(self, loc, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(loc))

    def wait_url_contains(self, text, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.url_contains(text))

    # --- 페이지 상태 확인 ---
    def wait_until_active(self, name, menu_type="bucket", max_retries=10):
        """요소가 '활성' 상태(Success Chip)가 될 때까지 대기"""
        for _ in range(max_retries):
            try:
                # 해당 이름의 행에서 활성 상태 칩이 있는지 확인
                # locator.STATUS_ACTIVE_TAG를 활용하거나 해당 행의 텍스트 확인
                el = self.driver.find_element(By.XPATH, f"//tr[contains(., '{name}')]//span[contains(@class, 'MuiChip-colorSuccess')]")
                if el.is_displayed(): return True
            except:
                self.driver.refresh()
                time.sleep(2)
        return False

    # --- 버킷 동작 ---
    def create_bucket(self, name):
        """테스트 코드에서 요구하는 통합 버킷 생성 메서드"""
        self.click_create_bucket_button()
        self.enter_bucket_name(name)
        self.submit_bucket_creation()

    def click_create_bucket_button(self):
        self.wait_clickable(locator.CREATE_BUCKET_OPEN_BUTTON).click()

    def enter_bucket_name(self, name):
        el = self.wait_visibility_element(locator.BUCKET_NAME_INPUT)
        el.clear()
        el.send_keys(name)

    def submit_bucket_creation(self):
        self.wait_clickable(locator.BUCKET_SUBMIT_BUTTON).click()

    # --- 리스트 및 수정/삭제 공통 ---
    def click_item_from_list(self, name):
        # 토스트 메시지 대기 및 제거
        try:
            WebDriverWait(self.driver, 3).until(EC.invisibility_of_element_located(locator.SUCCESS_TOAST))
        except: pass
        
        # 요소 탐색 (정확한 텍스트 매칭)
        xpath = f"//*[(self::p or self::td or self::h5) and text()='{name}']"
        el = self.wait_clickable((By.XPATH, xpath))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", el)
        time.sleep(0.5)
        el.click()

    def update_bucket_name(self, name):
        el = self.wait_visibility_element(locator.EDIT_NAME_INPUT)
        el.clear()
        el.send_keys(name)
        self.click_save_button()

    def delete_bucket(self):
        self.wait_clickable(locator.OUTLINED_DELETE_BTN).click() # 상세페이지 내 삭제 버튼
        self.wait_clickable(locator.CONFIRM_DELETE_BTN).click()

    # --- 사용자 동작 ---
    def create_user(self, name):
        self.wait_clickable(locator.CREATE_USER_OPEN_BUTTON).click()
        el = self.wait_visibility_element(locator.USER_NAME_INPUT)
        el.clear()
        el.send_keys(name)
        self.wait_clickable(locator.USER_SUBMIT_BUTTON).click()

    def delete_user_and_wait(self, name):
        try:
            self.wait_clickable(locator.OUTLINED_DELETE_BTN).click()
        except:
            self.wait_clickable(locator.DELETE_USER_BTN).click()
        self.wait_clickable(locator.CONFIRM_DELETE_BTN).click()

    # --- 권한 관련 ---
    def create_permission_grant(self, user_name):
        self.wait_clickable(locator.GRANT_CREATE_OPEN_BUTTON).click()
        self.wait_clickable(locator.USER_SELECT_INPUT).click()
        # 동적 로케이터 호출 방식 수정
        option_loc = locator.USER_OPTION_FROM_LIST(user_name)
        self.wait_clickable(option_loc).click()
        self.wait_clickable(locator.GRANT_FINAL_SUBMIT_BUTTON).click()

    # --- 메뉴 이동 ---
    def click_object_storage(self): self.wait_clickable(locator.OBJECT_STORAGE_MENU).click()
    def click_user_menu(self): self.wait_clickable(locator.USER_MENU).click()
    def click_bucket_menu(self): self.wait_clickable(locator.BUCKET_MENU).click()
    def click_dashboard(self): self.wait_clickable(locator.DASHBOARD_SUB_MENU).click()

    # --- 검증용 ---
    def is_bucket_page_visible(self): return self.wait_visibility_element((By.XPATH, "//h2[text()='버킷']")).is_displayed()
    def is_dashboard_visible(self): return self.wait_visibility_element((By.XPATH, "//h2[text()='대시보드']")).is_displayed()
    def is_bucket_created_successfully(self): return self.wait_visibility_element(locator.SUCCESS_TOAST).is_displayed()
    def is_bucket_gone_from_list(self, name): 
        time.sleep(1) # 삭제 반영 대기
        return name not in self.driver.page_source

    def delete_all_and_verify(self, user_name):
        # 1. 권한 삭제
        try:
            self.wait_clickable(locator.DELETE_PERMISSION_ICON_BTN).click()
            self.wait_clickable(locator.CONFIRM_DELETE_BTN).click()
            time.sleep(1)
        except: pass
        # 2. 버킷 삭제
        self.delete_bucket()
        self.wait_url_contains("/buckets")
        # 3. 사용자 삭제
        self.click_user_menu()
        self.click_item_from_list(user_name)
        self.delete_user_and_wait(user_name)