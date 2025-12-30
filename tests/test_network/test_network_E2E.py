import os
import pytest
from selenium.webdriver.common.by import By
from pages.main_page import MainPage
from utils import locator
import time
from selenium.common.exceptions import StaleElementReferenceException
from selenium.common.exceptions import TimeoutException
from tests.test_network.nic_E2E_base_test import BaseNetworkTest

class TestNetworkVN(BaseNetworkTest):
    endpoint = "virtual_network"
    test_name = "team1-test-vn"
    
    def test_add_network_vn(self, network_E2E_cleanup):
        try:
            self.navigate_to_menu(locator.NETWORK_VN_BTN)
            self.np.wait_clickable(locator.ADD_BTN).click()
            self.fill_field_and_submit(locator.NAME_FIELD, self.test_name, locator.SUBMIT_BTN)
            
            assert self.np.wait_visibility_element((By.XPATH, f"//tr[td[text()='{self.test_name}']]"))
            self.assert_resource_exists(self.test_name)
        finally:
            network_E2E_cleanup(self.endpoint, self.test_name)

    def test_edit_network_vn(self, create_vn_uuid, network_E2E_cleanup):
        edit_name = f"{self.test_name}-edit"
        try:
            self.navigate_to_menu(locator.NETWORK_VN_BTN)
            self.select_row_and_click_btn(self.test_name, locator.EDIT_BTN)
            self.fill_field_and_submit(locator.NAME_FIELD, edit_name, locator.EDIT_BTN)
            
            self.assert_resource_exists(edit_name)
        finally:   
            network_E2E_cleanup(self.endpoint, self.test_name)
            network_E2E_cleanup(self.endpoint, edit_name)

    def test_delete_network_vn(self, create_vn_uuid, network_E2E_cleanup):
        try:
            self.navigate_to_menu(locator.NETWORK_VN_BTN)
            self.select_row_and_click_btn(self.test_name, locator.DELETE_BTN)
            self.np.wait_clickable(locator.DELETE_SUBMIT_BTN).click()
            
            self.assert_resource_deleted(self.test_name)
        finally:
            network_E2E_cleanup(self.endpoint, self.test_name)
            
class TestNetworkSubnet:
    endpoint = "subnet"
    def test_add_subnet(self, network_api, network_E2E_set, create_vn_uuid, network_E2E_cleanup):
        test_name = "team1-test-subnet"
        np = MainPage(network_E2E_set)
        sbn_btn = np.wait_visibility_element(locator.NETWORK_SBN_BTN)
        sbn_btn.click()
        add_btn = np.wait_clickable(locator.ADD_BTN)
        add_btn.click()
        name = np.wait_clickable(locator.NAME_FIELD)
        name.clear()
        name.send_keys(f"{test_name}")
        conneted_vn_id = np.wait_clickable(locator.CONNECTED_VN_ID)
        conneted_vn_id.click()
        for i in range(5):
            try:
                select_item = np.wait_clickable((By.CSS_SELECTOR, f"li[data-value='{create_vn_uuid}']"))
                select_item.click()
                break
            except TimeoutException as e:
                print(f"{i+1}회 시도 중 다시 시도")
                time.sleep(1)
        else:
            pytest.fail
        submit_btn = np.wait_clickable(locator.SUBMIT_BTN)
        submit_btn.click()
        time.sleep(1)
        uuid = network_api.get_uuid_name(self.endpoint, test_name)
        assert uuid is not None
        network_E2E_cleanup(self.endpoint, test_name)
    
    def test_edit_subnet(self, network_api, network_E2E_set, create_subnet_uuid, network_E2E_cleanup):
        test_name = "team1-test-data"
        np = MainPage(network_E2E_set)
        sbn_btn = np.wait_visibility_element(locator.NETWORK_SBN_BTN)
        sbn_btn.click()
        np.wait_visibility_element((By.XPATH, f"//tr[td[text()='{test_name}']]")).click()
        edit_btn = np.wait_clickable(locator.EDIT_BTN)
        edit_btn.click()
        name = np.wait_clickable(locator.NAME_FIELD)
        name.clear()
        name.send_keys(f"{test_name}-edit")
        edit_btn = np.wait_clickable(locator.EDIT_BTN)
        edit_btn.click()
        time.sleep(1)
        uuid = network_api.get_uuid_name(self.endpoint, f"{test_name}-edit")
        assert uuid is not None 
        network_E2E_cleanup(self.endpoint, test_name)

         
    def test_delete_subnet(self, network_api, network_E2E_set, create_subnet_uuid):
        test_name = "team1-test-data"
        np = MainPage(network_E2E_set)
        sbn_btn = np.wait_visibility_element(locator.NETWORK_SBN_BTN)
        sbn_btn.click()
        for i in range(5):
            try:
                target_row = np.wait_visibility_element((By.XPATH, f"//tr[td[text()='{test_name}']]"))
                target_row.click()
                print(f"{i+1}회 시도 클릭 완료")
                break
            except StaleElementReferenceException as e:
                print(f"{i+1}회 시도 중 페이지 갱신됨, 다시 시도")
                time.sleep(1)
        else:
            pytest.fail
        delete_btn = np.wait_visibility_element(locator.DELETE_BTN)
        delete_btn.click()
        confirm_btn = np.wait_clickable(locator.DELETE_SUBMIT_BTN)
        confirm_btn.click()
        time.sleep(1)
        uuid = network_api.get_uuid_name(self.endpoint, test_name)
        assert uuid is None

class TestNetworkNIC:
    endpoint = "network_interface"
    def test_add_nic(self, network_api, network_E2E_set, network_E2E_cleanup, create_subnet_uuid):
        test_name = "team1-test-nic"
        np = MainPage(network_E2E_set)
        nic_btn = np.wait_visibility_element(locator.NETWORK_NIC_BTN)
        nic_btn.click()
        add_btn = np.wait_clickable(locator.ADD_BTN)
        add_btn.click()
        name = np.wait_visibility_element(locator.NAME_FIELD)
        name.clear()
        name.send_keys(test_name)
        conneted_sbn_id = np.wait_clickable(locator.CONNECTED_SBN_ID)
        conneted_sbn_id.click()
        for i in range(5):
            try:
                select_item = np.wait_clickable((By.CSS_SELECTOR, f"li[data-value='{create_subnet_uuid}']"))
                select_item.click()
                break
            except TimeoutException as e:
                print(f"{i+1}회 시도 중 다시 시도")
                time.sleep(1)
        else:
            pytest.fail
        submit_btn = np.wait_clickable(locator.SUBMIT_BTN)
        submit_btn.click()
        time.sleep(1)
        for i in range(5):
            try:
                uuid = network_api.get_uuid_name(self.endpoint, test_name)
                if uuid:
                    break
                next_btn = np.wait_clickable(locator.NEXT_BTN)
                network_E2E_set.execute_script("arguments[0].scrollIntoView();",next_btn)
                next_btn.click()
                time.sleep(1)
                break
            except TimeoutException as e:
                print(f"{i+1}회 시도 중 다시 시도")
                time.sleep(1)
        else:
            pytest.fail
        assert uuid is not None
        network_E2E_cleanup(self.endpoint, test_name)

    def test_edit_nic(self, network_api, network_E2E_set, create_nic_uuid, network_E2E_cleanup):
        test_name="team1-test-data"
        np = MainPage(network_E2E_set)
        nic_btn = np.wait_visibility_element(locator.NETWORK_NIC_BTN)
        nic_btn.click()
        np.wait_visibility_element((By.XPATH, f"//tr[td[text()='{test_name}']]")).click()
        edit_btn = np.wait_clickable(locator.EDIT_BTN)
        edit_btn.click()
        name = np.wait_visibility_element(locator.NAME_FIELD)
        name.clear()
        name.send_keys(f"{test_name}-edit")
        edit_btn = np.wait_clickable(locator.EDIT_BTN)
        edit_btn.click()
        time.sleep(1)
        uuid = network_api.get_uuid_name(self.endpoint, f"{test_name}-edit")
        assert uuid is not None 
        network_E2E_cleanup(self.endpoint, test_name)
        
    def test_delete_nic(self, network_api, network_E2E_set, create_nic_uuid):
        test_name="team1-test-data"
        np = MainPage(network_E2E_set)
        nic_btn = np.wait_visibility_element(locator.NETWORK_NIC_BTN)
        nic_btn.click()
        for i in range(5):
            try:
                target_row = np.wait_visibility_element((By.XPATH, f"//tr[td[text()='{test_name}']]"))
                target_row.click()
                print(f"{i+1}회 시도 클릭 완료")
                break
            except StaleElementReferenceException as e:
                print(f"{i+1}회 시도 중 페이지 갱신됨, 다시 시도")
                time.sleep(1)
        else:
            pytest.fail
        delete_btn = np.wait_visibility_element(locator.DELETE_BTN)
        delete_btn.click()
        confirm_btn = np.wait_clickable(locator.DELETE_SUBMIT_BTN)
        confirm_btn.click()
        time.sleep(1)
        uuid = network_api.get_uuid_name(self.endpoint, test_name)
        assert uuid is None