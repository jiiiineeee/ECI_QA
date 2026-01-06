import pytest
from selenium.webdriver.common.by import By
from utils import locator
import time
from tests.test_network.test_network_e2e.nic_e2e_base_test import BaseNetworkTest
import random

class TestNetworkVN(BaseNetworkTest):
    endpoint = "virtual_network"
    menu = locator.NETWORK_VN_BTN

    def test_add_vn(self, network_E2E_cleanup):
        test_name = f"team1-test-vn{random.randint(1000,9999)}"
        try:
            self.common_simple_add_flow(self.menu,test_name)
            self.assert_resource_exists(test_name)
        finally:
            network_E2E_cleanup(self.endpoint, test_name)
    
    def test_get_network_vn(self):
        list = self.get_ui_and_api_uuids(self.menu, self.endpoint)
       
        for i in list:
            assert i["uuid"] is not None

    @pytest.mark.parametrize("create_vn_uuid", [f"team1-test-vn{random.randint(1000,9999)}"], indirect=True)   
    def test_edit_vn(self, create_vn_uuid, network_E2E_cleanup):
        test_name = create_vn_uuid["name"]
        edit_name = f"{test_name}-edit"
        
        try:
            self.common_edit_flow(self.menu, test_name, edit_name)
            self.assert_resource_exists(edit_name)
        finally:   
            network_E2E_cleanup(self.endpoint, test_name)
            network_E2E_cleanup(self.endpoint, edit_name)

    @pytest.mark.parametrize("create_vn_uuid", [f"team1-del-vn{random.randint(1000,9999)}"], indirect=True)
    def test_delete_vn(self, create_vn_uuid, network_E2E_cleanup):
        test_name = create_vn_uuid["name"] # 기존 오타 수정
        try:
            self.common_delete_flow(self.menu, test_name)
            self.assert_resource_deleted(test_name)
        finally:
            network_E2E_cleanup(self.endpoint, test_name)