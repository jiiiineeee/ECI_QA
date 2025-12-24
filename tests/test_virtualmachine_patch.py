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

class TestVirtualMachinePatch:
    def test_patch_vm(self, api_client, created_vm):
        vm_id = created_vm
        endpoint = f"{api_client.base_url}/compute/virtual_machine/{vm_id}"

        payload = {"name":"team01-vm"}  # 바꾸고 싶은 값
        response = api_client.patch(endpoint, json=payload)

        print(response.status_code)
        print(response.json())

        assert response.status_code in [200, 204], f"수정 실패: {response.text}"
