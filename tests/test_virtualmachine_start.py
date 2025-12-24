# from selenium import webdriver
# from selenium.webdriver.support import expected_conditions as EC
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.common.keys import Keys
# from api.sample_api import UserAPI
# from pages.login_page import LoginPage
# from pages.main_page import MainPage
# from pages.base_page import BasePage
# from utils import locator
# import pytest
# from unittest.mock import patch, MagicMock

# class TestVirtualMachineStart:
#     def test_start_vm(self, api_client, created_vm):
#         vm_id = created_vm

#         endpoint = f"{api_client.base_url}/compute/virtual_machine_allocation"

#         payload = {
#             "machine_id":created_vm,
#             "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"
#             }

#         # 1️⃣ 실행 요청
#         res = api_client.post(endpoint, json=payload)

#         assert res.status_code in [200, 202], res.text

#         # 2️⃣ 상태 확인
#         get_res = api_client.get(
#             f"{api_client.base_url}/compute/virtual_machine_allocation/{vm_id}"
#         )
#         assert get_res.status_code == 200

#         status = get_res.json().get("status")
#         print("VM 상태:", status)

#         assert status in ["started", "idle"], f"예상치 못한 상태: {status}"

