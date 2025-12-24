import pytest
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.keys import Keys
from api.sample_api import UserAPI
from api.network_api import NetworkAPI
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.base_page import BasePage
from utils import locator
import time

# class TestSample1:
#     def test_get_users_list_success():
#         user_api = UserAPI()
        
#         # API 호출
#         response = user_api.get_users()
        
#         # 1. 상태 코드 검증
#         assert response.status_code == 200
        
#         # 2. 데이터 검증
#         data = response.json()
        
#         # 리스트(List) 타입인지 확인
#         assert isinstance(data, list)
#         # 데이터가 1개 이상 있는지 확인
#         assert len(data) > 0
        
#         # 첫 번째 유저의 이름 출력 (name 키 사용)
#         print(f"\n성공! 첫 번째 유저 이름: {data[0]['name']}")


# class TestSample2:
#     @pytest.fixture(autouse=True)
#     def setup(self, browser_open):
#         self.main = MainPage(browser_open)

#     def test_login(self):
#         element = self.main.wait_visibility_element(locator.PROFILE_BTN)
#         assert element.is_displayed(), "테스트 실패"

# class TestSample3:
#     @pytest.fixture(autouse=True)
#     def setup(self, browser_open):
#         self.main = MainPage(browser_open)

#     def test_add_nic(self):
#         network_api = NetworkAPI()

#         response = network_api.add_network_interface()
        
#         assert response.status_code == 200


        
class TestSample2:
    @pytest.fixture(autouse=True)
    def setup(self, browser_open):
        self.main = MainPage(browser_open)

    def test_login(self):
        element = self.main.wait_visibility_element(locator.PROFILE_BTN)
        assert element.is_displayed(), "테스트 실패"
        token = self.main.get_auth_token()
        print(f"{token}")

