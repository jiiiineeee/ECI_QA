import pytest
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.keys import Keys
from api.sample_api import UserAPI
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.base_page import BasePage
from utils import locator

class TestBlockStorage1:
    @pytest.fixture(autouse=True)
    def setup(self, browser_open):
        self.main = MainPage(browser_open)

    def test_login(self):
        element = self.main.wait_visibility_element(locator.PROFILE_BTN)
        assert element.is_displayed(), "테스트 실패"

    def test_blockStorage1(self):
        self.main.wait_clickable(locator.BLOCK_STORAGE_BTN1).click()
        self.main.wait_clickable(locator.BLOCK_STORAGE_BTN).click()

    