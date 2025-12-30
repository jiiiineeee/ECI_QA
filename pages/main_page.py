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