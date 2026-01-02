import pytest
import time
from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException
from selenium.common.exceptions import TimeoutException
from pages.main_page import MainPage
from utils import locator

class BaseNetworkTest:
    endpoint = None

    @pytest.fixture(autouse=True)
    def setup_method(self, network_E2E_set, network_api):
        self.np = MainPage(network_E2E_set)
        self.api = network_api
        self.driver = network_E2E_set

    def navigate_to_menu(self, menu_locator):
        element = self.np.wait_visibility_element(menu_locator)
        element.click()

    def retry_click_on_stale(self, locator_tuple, retries=5):
        for i in range(retries):
            try:
                element = self.np.wait_clickable(locator_tuple)
                self.driver.execute_script("arguments[0].click();", element)
                return element
            except StaleElementReferenceException:
                time.sleep(1)
        pytest.fail
    
    def retry_search_target_name(self, name):
        for i in range(5):
            try:
                uuid = self.api.get_uuid_name(self.endpoint, name)
                if uuid:
                    return uuid 

                next_btn = self.np.wait_presence(locator.NEXT_BTN, 30)
                is_disabled = next_btn.get_attribute("disabled") is not None or "Mui-disabled" in next_btn.get_attribute("class")
                if is_disabled:
                    break 
                self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", next_btn)
                time.sleep(0.5)
                self.driver.execute_script("arguments[0].click();", next_btn)
                time.sleep(1) 
            except Exception as e:
                time.sleep(1)
                
        pytest.fail(f"리스트를 모두 확인했으나 '{name}'을(를) 찾지 못했습니다.")

    def assert_resource_exists(self, name):
        time.sleep(1) 
        uuid = self.api.get_uuid_name(self.endpoint, name)
        assert self.np.wait_visibility_element((By.XPATH, f"//tr[td[text()='{name}']]"))
        assert uuid is not None
        return uuid

    def assert_resource_deleted(self, name):
        time.sleep(1)
        uuid = self.api.get_uuid_name(self.endpoint, name)
        assert uuid is None

    def select_row_and_click_btn(self, row_name, btn_locator):
        self.retry_click_on_stale((By.XPATH, f"//tr[td[text()='{row_name}']]"))
        self.np.wait_clickable(btn_locator).click()

    def fill_field_and_submit(self, field_locator, value, submit_locator):
        field = self.np.wait_visibility_element(field_locator)
        field.clear()
        field.send_keys(value)
        self.np.wait_clickable(submit_locator).click()
    
    def wait_and_click(self, by_locator):
        element = self.np.wait_clickable(by_locator)
        element.click()
    
    def wait_and_send_keys(self, by_locator, keys:str):
        element = self.np.wait_visibility_element(by_locator)
        element.clear()
        element.send_keys(keys)
    
    def return_target_list_value(self, target_name):
        target = target_name["id"] if isinstance(target_name, dict) else target_name
        return (By.CSS_SELECTOR, f"li[data-value='{target_name}']")

    def return_target_row(self, target_name):
        target = target_name["name"] if isinstance(target_name, dict) else target_name
        return (By.XPATH, f"//tr[td[text()='{target_name}']]")
    
    def get_ui_table_names(self):
        elements = self.driver.find_elements(*locator.NAME_COLUMN_LOCATOR)
        ui_names = [el.text.strip() for el in elements if el.text.strip()]
        return ui_names
 