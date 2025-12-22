from selenium.webdriver.common.by import By
from selenium import webdriver
from utils import locator
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage
from pages.main_page import MainPage

class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def login(self):
        id_input = self.wait_visibility_element(locator.USERNAME_INPUT)
        id_input.clear()
        id_input.send_keys()
        pw_input = self.wait_visibility_element(locator.PASSWORD_INPUT)
        pw_input.clear()
        pw_input.send_keys()
        self.wait_clickable(locator.LOGIN_BTN).click()
        return MainPage(self.driver)