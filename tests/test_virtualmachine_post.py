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

class TestVirtualMachinePost:
    def test_post_vm(self, api_client, created_vm):
        """
        created_vm fixture가 이미 VM 생성
        성공적으로 생성됐는지 확인
        """
        vm_id = created_vm
        assert vm_id is not None
        print(f"생성된 VM ID: {vm_id}")