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
import os

class TestVirtuaClusterPost:
    def test_post_vc(self, api_client, created_vc):
        """
        created_vc fixture가 이미 VC 생성
        성공적으로 생성됐는지 확인
        """
        vc_id = created_vc
        assert vc_id is not None
        print(f"생성된 VC ID: {vc_id}")