from selenium.webdriver.common.by import By
from selenium import webdriver
from utils import locator
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage
from utils import locator
import requests
import os

class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
    
    def get_auth_token(self):
        auth_token_value = self.driver.execute_script("return window.localStorage.getItem('accessToken');")
        file_path = os.path.join('data','accessTokenValue.txt')
        print(f"억세스 토큰값 : {auth_token_value}")
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write("추출한 액세스 토큰:\n")
            f.write(f"{auth_token_value}")
    
    def page_load(self):
        try:
            self.wait_visibility_element(locator.PROFILE_BTN)
            self.get_auth_token()
            return True
        
        except Exception as e:
            ### 타임아웃 발생 시
            print(f"메인 페이지 로드 실패 (Timeout): {e}")
            return False
        
        