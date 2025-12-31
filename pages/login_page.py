from selenium.webdriver.common.by import By
from utils import locator
from pages.base_page import BasePage
from pages.main_page import MainPage
from config.config import Config


class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def login(self):
        # ID 입력
        id_input = self.wait_visibility_element(locator.USERNAME_INPUT)
        id_input.clear()
        id_input.send_keys(Config.TEST_ID)

        # PW 입력
        pw_input = self.wait_visibility_element(locator.PASSWORD_INPUT)
        pw_input.clear()
        pw_input.send_keys(Config.TEST_PW)

        # 로그인 버튼 클릭
        self.wait_clickable(locator.LOGIN_BTN).click()

        return MainPage(self.driver)
