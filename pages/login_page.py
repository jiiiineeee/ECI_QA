from selenium.webdriver.common.by import By
from selenium import webdriver
from utils import locator
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage
from pages.main_page import MainPage
from dotenv import load_dotenv
import os

class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def login(self):
        load_dotenv()
        id_input = self.wait_visibility_element(locator.USERNAME_INPUT)
        id_input.clear()
        test_id = os.environ.get("test_id")
        id_input.send_keys(test_id)
        pw_input = self.wait_visibility_element(locator.PASSWORD_INPUT)
        pw_input.clear()
        test_pw = os.environ.get("test_pw")
        pw_input.send_keys(test_pw)
        self.wait_clickable(locator.LOGIN_BTN).click()
        return MainPage(self.driver)
