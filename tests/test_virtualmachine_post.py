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

# class TestVirtualMachinePost:
#     def test_create_virtual_machine(self, api_client):
#         payload = {
#             "name":"vm-20251223-team1",
#             "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
#             "instance_type_id":"4c08f395-0679-4abc-a38d-ca108c0e1a42",
#             "always_on":False,
#             "dr":False,
#             "username":"elice",
#             "password":"VMcreateteam1",
#             "on_init_script":""
#             }

#         storage_endpoint = f"{api_client.base_url}/compute/virtual_machine"
#         response = api_client.post(storage_endpoint, json=payload)
           
#         assert response.status_code in [200, 201], f"생성 실패: {response.text}"

class TestVirtualMachinePost:
    def test_create_vm(self, api_client, created_vm):
        """
        created_vm fixture가 이미 VM 생성
        성공적으로 생성됐는지 확인
        """
        vm_id = created_vm
        assert vm_id is not None
        print(f"생성된 VM ID: {vm_id}")