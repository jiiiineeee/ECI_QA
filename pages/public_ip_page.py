from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from utils import locator


class PublicIPPage(BasePage):

    def wait_page_loaded(self):
        self.wait.until(
            EC.visibility_of_element_located(locator.CREATE_ICON)
        )

    def _get_ip_set(self):
        rows = self.driver.find_elements(*locator.PUBLIC_IP_TABLE_ROWS)
        return {
            row.find_element(*locator.PUBLIC_IP_ROW_IP_CELL).text
            for row in rows
        }

    def create_public_ip_and_get_new_ip(self):
        before = self._get_ip_set()

        self.wait.until(
            EC.element_to_be_clickable(locator.CREATE_ICON)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(locator.MODAL_CREATE_BTN)
        ).click()

        self.wait.until(lambda d: len(self._get_ip_set()) > len(before))
        return (self._get_ip_set() - before).pop()

    def open_public_ip_by_ip(self, ip):
        rows = self.driver.find_elements(*locator.PUBLIC_IP_TABLE_ROWS)
        for row in rows:
            if row.find_element(*locator.PUBLIC_IP_ROW_IP_CELL).text == ip:
                row.click()
                return
        raise AssertionError(f"{ip} 상세 진입 실패")

    # =========================
    # 수정 1회차: NIC 연결
    # =========================
    def attach_network_interface(self):
        self.wait.until(
            EC.element_to_be_clickable(locator.EDIT_BTN)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(locator.NIC_DROPDOWN_BTN)
        ).click()

        # 첫 번째 옵션 하나 선택 (환경 의존 최소화)
        self.wait.until(
            EC.element_to_be_clickable(locator.NIC_OPTION)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(locator.SAVE_BTN)
        ).click()

    # =========================
    # 수정 2회차: NIC 해제
    # =========================
    def detach_network_interface(self):
        self.wait.until(
            EC.element_to_be_clickable(locator.EDIT_BTN)
        ).click()

        input_el = self.wait.until(
            EC.presence_of_element_located(locator.NIC_AUTOCOMPLETE_INPUT)
        )

        ActionChains(self.driver) \
            .move_to_element(input_el) \
            .pause(0.2) \
            .perform()

        self.wait.until(
            EC.element_to_be_clickable(locator.NIC_CLEAR_BTN)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(locator.SAVE_BTN)
        ).click()

    def delete_public_ip(self):
        self.wait.until(
            EC.element_to_be_clickable(locator.DELETE_BTN)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(locator.CONFIRM_DELETE_BTN)
        ).click()
