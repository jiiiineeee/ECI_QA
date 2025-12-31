import pytest
from selenium.webdriver.common.by import By
from utils import locator
import time
from tests.test_network.nic_E2E_base_test import BaseNetworkTest
import random

class TestNetworkVN(BaseNetworkTest):
    endpoint = "virtual_network"

    def test_add_vn(self, network_E2E_cleanup):
        test_name = f"team1-test-vn{str(random.randint(1000,9999))}"
        try:
            self.navigate_to_menu(locator.NETWORK_VN_BTN)
            self.np.wait_clickable(locator.ADD_BTN).click()
            self.fill_field_and_submit(locator.NAME_FIELD, test_name, locator.SUBMIT_BTN)
            self.assert_resource_exists(test_name)
        finally:
            network_E2E_cleanup(self.endpoint, test_name)
    
    def test_get_network_vn(self):
        self.navigate_to_menu(locator.NETWORK_VN_BTN)
        time.sleep(1) 
        ui_names = self.get_ui_table_names()
        for name in ui_names:
            uuid = self.api.get_uuid_name(self.endpoint, name)
            assert uuid is not None, f"'{name}'을 API에서 찾을 수 없습니다."
        

    @pytest.mark.parametrize("create_vn_uuid", [f"team1-test-vn{random.randint(1000,9999)}"], indirect=True)   
    def test_edit_vn(self, create_vn_uuid, network_E2E_cleanup):
        test_name = create_vn_uuid["name"]
        edit_name = f"{test_name}-edit"
        
        try:
            self.navigate_to_menu(locator.NETWORK_VN_BTN)
            self.select_row_and_click_btn(test_name, locator.EDIT_BTN)
            self.fill_field_and_submit(locator.NAME_FIELD, edit_name, locator.SAVE_BTN)
            time.sleep(1)
            self.navigate_to_menu(locator.NETWORK_VN_BTN)
            self.assert_resource_exists(edit_name)
        finally:   
            network_E2E_cleanup(self.endpoint, test_name)
            network_E2E_cleanup(self.endpoint, edit_name)

    @pytest.mark.parametrize("create_vn_uuid", [f"team1-del-vn{random.randint(1000,9999)}"], indirect=True)
    def test_delete_vn(self, create_vn_uuid, network_E2E_cleanup):
        test_name = create_vn_uuid["name"]
        try:
            self.navigate_to_menu(locator.NETWORK_VN_BTN)
            self.select_row_and_click_btn(test_name, locator.DELETE_BTN)
            self.np.wait_clickable(locator.DELETE_SUBMIT_BTN).click()
            
            self.assert_resource_deleted(test_name)
        finally:
            network_E2E_cleanup(self.endpoint, test_name)