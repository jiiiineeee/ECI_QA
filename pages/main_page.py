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
        try:
            token = self.wait.until(lambda d: d.execute_script(
                "return window.localStorage.getItem('accessToken');"
            ))
            
            if token and token != "null":
                return str(token)
            return "None"
            
        except Exception as e:
            print(f"토큰 추출 중 타임아웃 발생: {e}")
            return "None"
    
    def page_load(self):
        try:
            self.wait_visibility_element(locator.PROFILE_BTN)
            return True
        
        except Exception as e:
            ### 타임아웃 발생 시
            print(f"메인 페이지 로드 실패 (Timeout): {e}")
            return False
