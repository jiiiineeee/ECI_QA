import pytest
from selenium.webdriver.common.by import By
from utils import locator
import time
from tests.test_network.test_network_e2e.nic_e2e_base_test import BaseNetworkTest
import random

class TestNetworkSubnet(BaseNetworkTest):
    endpoint = "subnet"
    menu = locator.NETWORK_SBN_BTN
    
    def test_add_subnet(self, create_vn_uuid, network_E2E_cleanup):
        test_name = f"team1-test-subnet{random.randint(1000,9999)}"
        try:
            self.common_add_flow(self.menu, test_name, locator.CONNECTED_VN_ID, create_vn_uuid["id"])
            self.assert_resource_exists(test_name)
        finally:
            network_E2E_cleanup(self.endpoint, test_name)
    
    def test_get_network_subnet(self):
        list = self.get_ui_and_api_uuids(self.menu, self.endpoint)
       
        for i in list:
            assert i["uuid"] is not None

    @pytest.mark.parametrize("create_subnet_uuid", [f"team1-test-subnet{random.randint(1000,9999)}"], indirect=True)
    def test_edit_subnet(self, create_subnet_uuid, network_E2E_cleanup):
        test_name = create_subnet_uuid["name"]
        edit_name = f"{test_name}-edit"
        try:
            self.common_edit_flow(self.menu, test_name, edit_name)
            self.assert_resource_exists(edit_name)
        finally:
            network_E2E_cleanup(self.endpoint, test_name)
            network_E2E_cleanup(self.endpoint, edit_name)
   
    @pytest.mark.parametrize("create_subnet_uuid", [f"team1-test-subnet{random.randint(1000,9999)}"], indirect=True)    
    def test_delete_subnet(self, create_subnet_uuid, network_E2E_cleanup):
        test_name = create_subnet_uuid["name"]
        try:
            self.common_delete_flow(self.menu, test_name)
        finally:
            network_E2E_cleanup(self.endpoint, test_name)