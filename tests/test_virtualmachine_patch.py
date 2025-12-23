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

# class TestVirtualMachinePatch:
#     def test_patch_virtual_machine(self, api_client):
#         # 1️⃣ 기존 가상머신 목록 조회
#         endpoint = f"{api_client.base_url}/api/user/resource/compute/virtual_machine"
#         list_res = api_client.get(endpoint)

#         if list_res.status_code != 200:
#             pytest.fail(f"VM 목록 조회 실패: {list_res.status_code}, {list_res.text}")

#         all_vms = list_res.json()
#         if not all_vms:
#             pytest.fail("수정할 가상머신이 존재하지 않습니다.")

#         # 2️⃣ 가장 최근 가상머신 선택
#         target_vm = all_vms[-1]
#         vm_id = target_vm['id']

#         # 3️⃣ PATCH 요청 (예: instance_type 변경)
#         patch_endpoint = f"{endpoint}/{vm_id}"
#         payload = {"instance_type_id": "medium"}  # 바꾸고 싶은 값만 넣기
#         response = api_client.patch(patch_endpoint, json=payload)

#         print(response.status_code)
#         print(response.json())

#         # 4️⃣ 상태코드 확인
#         assert response.status_code in [200, 204], f"수정 실패: {response.text}"

#         # 5️⃣ 실제 값 확인 (200 OK일 경우)
#         if response.status_code == 200:
#             body = response.json()
#             assert body["instance_type_id"] == payload["instance_type_id"]

class TestVirtualMachinePatch:
    def test_patch_instance_type(self, api_client, created_vm):
        vm_id = created_vm
        endpoint = f"{api_client.base_url}/compute/virtual_machine/{vm_id}"

        payload = {"name":"team01-vm"}  # 바꾸고 싶은 값
        response = api_client.patch(endpoint, json=payload)

        print(response.status_code)
        print(response.json())

        assert response.status_code in [200, 204], f"수정 실패: {response.text}"

        # if response.status_code == 200:
        #     body = response.json()
        #     assert body["name"] == payload["name"]