import pytest
import time
from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException, ElementClickInterceptedException
from selenium.webdriver.support.ui import WebDriverWait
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

    def common_add_flow(self, menu_locator, test_name, parent_id_locator, parent_id):
        self.navigate_to_menu(menu_locator)
        self.wait_and_click(locator.ADD_BTN)
        self.wait_and_send_keys(locator.NAME_FIELD, test_name)
        self.wait_and_click(parent_id_locator)
        self.retry_click_on_stale((By.XPATH, f"//li[contains(text(), '{parent_id}')]"))
        self.wait_and_click(locator.SUBMIT_BTN)
        self.check_resource_exists(test_name)
        
    def get_ui_and_api_uuids(self, menu, endpoint):
        self.navigate_to_menu(menu)
        ui_names = self.get_ui_table_names()
        results = []
        for name in ui_names:
            try:
                WebDriverWait(self.driver, 5).until(
                    lambda _: self.api.get_uuid_name(endpoint, name) is not None
                )
            except:
                pass
            uuid = self.api.get_uuid_name(endpoint, name)
            results.append({"name": name, "uuid": uuid})
            
        return results
    
    def common_edit_flow(self, menu, test_name, edit_name):
        self.navigate_to_menu(menu)
        self.wait_and_click(self.return_target_row(test_name))
        self.wait_and_click(locator.EDIT_BTN)
        self.fill_field_and_submit(locator.NAME_FIELD, edit_name, locator.SAVE_BTN)
        self.retry_click_on_stale(menu)

    def common_delete_flow(self, menu, test_name):
        self.navigate_to_menu(menu)
        self.retry_click_on_stale(self.return_target_row(test_name))
        self.wait_and_click(locator.DELETE_BTN)
        self.wait_and_click(locator.DELETE_SUBMIT_BTN)
        self.check_resource_not_exists(test_name)
    
    def common_simple_add_flow(self, menu, name):
        self.navigate_to_menu(menu)
        self.wait_and_click(locator.ADD_BTN)
        self.wait_and_send_keys(locator.NAME_FIELD, name)
        self.wait_and_click(locator.SUBMIT_BTN)
        self.check_resource_exists(name)

    def navigate_to_menu(self, menu_locator):
        element = self.np.wait_visibility_element(menu_locator)
        element.click()

    def retry_click_on_stale(self, locator_tuple, retries=5):
        for i in range(retries):
            try:
                element = self.np.wait_clickable(locator_tuple)
                element.click()
                return element
            except (StaleElementReferenceException, ElementClickInterceptedException) as e:
                if i == retries - 1:
                    pytest.fail("테스트 실패")
    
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
                time.sleep(0.5)

            except Exception as e:
                continue
                
        pytest.fail(f"리스트를 모두 확인했으나 '{name}'을(를) 찾지 못했습니다.")

    def check_resource_exists(self, name):
        return self.np.wait_visibility_element((By.XPATH, f"//tr[td[text()='{name}']]"))
    
    def check_resource_not_exists(self, name):
        return self.np.wait_invisibility_element((By.XPATH, f"//tr[td[text()='{name}']]"))
    
    def assert_resource_exists(self, name):
        uuid = self.api.get_uuid_name(self.endpoint, name)
        assert self.np.wait_visibility_element((By.XPATH, f"//tr[td[text()='{name}']]"))
        assert uuid is not None
        return uuid

    def assert_resource_deleted(self, name, timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda _: self.api.get_uuid_name(self.endpoint, name) is None
            )
        except:
            pass
        uuid = self.api.get_uuid_name(self.endpoint, name)
        assert uuid is None, f"삭제 후 API 조회 결과가 여전히 존재함: {uuid}"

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
        try:
            elements = self.np.wait_visibility_all_element(locator.NAME_COLUMN_LOCATOR, timeout=3)
            return [el.text for el in elements]
        except:
            return []