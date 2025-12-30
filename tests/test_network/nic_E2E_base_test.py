import pytest
import time
from selenium.webdriver.common.by import By
from selenium.common.exceptions import StaleElementReferenceException
from pages.main_page import MainPage

class BaseNetworkTest:
    endpoint = None

    @pytest.fixture(autouse=True)
    def setup_method(self, network_E2E_set, network_api):
        self.np = MainPage(network_E2E_set)
        self.api = network_api
        self.driver = network_E2E_set

    def navigate_to_menu(self, menu_locator):
        self.np.wait_visibility_element(menu_locator).click()

    def retry_click_on_stale(self, locator_tuple, retries=5):
        for i in range(retries):
            try:
                element = self.np.wait_visibility_element(locator_tuple)
                element.click()
                return element
            except StaleElementReferenceException:
                time.sleep(1)
        pytest.fail(f"{retries}회 시도 후에도 클릭에 실패했습니다: {locator_tuple}")

    def assert_resource_exists(self, name):
        time.sleep(1) 
        uuid = self.api.get_uuid_name(self.endpoint, name)
        assert uuid is not None, f"검증 실패: '{name}'이 API 상에 존재하지 않습니다."
        return uuid

    def assert_resource_deleted(self, name):
        time.sleep(1)
        uuid = self.api.get_uuid_name(self.endpoint, name)
        assert uuid is None, f"검증 실패: '{name}'이 삭제되지 않고 API에 남아있습니다."

    def select_row_and_click_btn(self, row_name, btn_locator):
        self.retry_click_on_stale((By.XPATH, f"//tr[td[text()='{row_name}']]"))
        self.np.wait_clickable(btn_locator).click()

    def fill_field_and_submit(self, field_locator, value, submit_locator):
        field = self.np.wait_visibility_element(field_locator)
        field.clear()
        field.send_keys(value)
        self.np.wait_clickable(submit_locator).click()