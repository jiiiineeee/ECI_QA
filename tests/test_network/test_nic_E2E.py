import pytest
from selenium.webdriver.common.by import By
from utils import locator
import time
from tests.test_network.nic_E2E_base_test import BaseNetworkTest
import random

class TestNetworkNIC(BaseNetworkTest):
    endpoint = "network_interface"
    
    def test_add_nic(self, create_subnet_uuid, network_E2E_cleanup):
        test_name = f"team1-test-nic{str(random.randint(1000,9999))}"
        subnet_id = create_subnet_uuid["id"]
        try:
            self.navigate_to_menu(locator.NETWORK_NIC_BTN)
            self.wait_and_click(locator.ADD_BTN)
            self.wait_and_send_keys(locator.NAME_FIELD, f"{test_name}")
            self.wait_and_click(locator.CONNECTED_SBN_ID)
            self.retry_click_on_stale(self.return_target_list_value(subnet_id))
            self.wait_and_click(locator.SUBMIT_BTN)
            time.sleep(1)
            self.retry_search_target_name(test_name)
            self.assert_resource_exists(test_name)
        finally:
            network_E2E_cleanup(self.endpoint, test_name)
    
    def test_get_network_nic(self):
        self.navigate_to_menu(locator.NETWORK_NIC_BTN)
        time.sleep(1) 
        ui_names = self.get_ui_table_names()
        for name in ui_names:
            uuid = self.api.get_uuid_name(self.endpoint, name)
            assert uuid is not None, f"'{name}'을 API에서 찾을 수 없습니다."

    @pytest.mark.parametrize("create_nic_uuid", [f"team1-test-subnet{random.randint(1000,9999)}"], indirect=True)
    def test_edit_nic(self, create_nic_uuid, network_E2E_cleanup):
        test_name = create_nic_uuid["name"]
        edit_name = f"{test_name}-edit"
        try:
            self.navigate_to_menu(locator.NETWORK_NIC_BTN)
            self.retry_search_target_name(test_name)
            self.wait_and_click(self.return_target_row(test_name))
            self.wait_and_click(locator.EDIT_BTN)
            self.fill_field_and_submit(locator.NAME_FIELD, edit_name, locator.SAVE_BTN)
            time.sleep(1)
            self.navigate_to_menu(locator.NETWORK_NIC_BTN)
            self.assert_resource_exists(edit_name)
        finally:
            network_E2E_cleanup(self.endpoint, test_name)
            network_E2E_cleanup(self.endpoint, edit_name)
    
    @pytest.mark.parametrize("create_nic_uuid", [f"team1-test-subnet{random.randint(1000,9999)}"], indirect=True)
    def test_delete_nic(self, create_nic_uuid, network_E2E_cleanup):
        test_name = create_nic_uuid["name"]
        try:
            self.navigate_to_menu(locator.NETWORK_NIC_BTN)
            self.retry_click_on_stale(self.return_target_row(test_name))
            self.wait_and_click(locator.DELETE_BTN)
            self.wait_and_click(locator.DELETE_SUBMIT_BTN)
            self.assert_resource_deleted(test_name)
        finally:
            network_E2E_cleanup(self.endpoint, test_name)