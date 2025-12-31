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
        ip_set = set()
        for row in rows:
            try:
                ip = row.find_element(
                    *locator.PUBLIC_IP_ROW_IP_CELL
                ).text
                ip_set.add(ip)
            except Exception:
                continue
        return ip_set

    # =========================
    # 공인 IP 생성 (zone 선택 포함)
    # =========================
    def create_public_ip_and_get_new_ip(self):
        before = self._get_ip_set()

        # + 버튼
        self.wait.until(
            EC.element_to_be_clickable(locator.CREATE_ICON)
        ).click()

        # 🔴 zone 선택 (필수)
        self.wait.until(
            EC.element_to_be_clickable(locator.ZONE_DROPDOWN)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(locator.ZONE_OPTION)
        ).click()

        # 생성
        self.wait.until(
            EC.element_to_be_clickable(locator.MODAL_CREATE_BTN)
        ).click()

        # 리스트 증가 대기
        self.wait.until(
            lambda d: len(self._get_ip_set()) > len(before)
        )

        return (self._get_ip_set() - before).pop()

    def open_public_ip_by_ip(self, ip):
        """
        리스트 갱신/비동기 렌더링 대응 버전
        """
        def _find_and_click(driver):
            rows = driver.find_elements(*locator.PUBLIC_IP_TABLE_ROWS)
            for row in rows:
                try:
                    cell = row.find_element(
                        *locator.PUBLIC_IP_ROW_IP_CELL
                    )
                    if cell.text.strip() == ip:
                        row.click()
                        return True
                except Exception:
                    continue
            return False

        # 최대 timeout 동안 재시도
        self.wait.until(lambda d: _find_and_click(d))


    # =========================
    # NIC 연결
    # =========================
    def attach_network_interface(self):
        self.wait.until(
            EC.element_to_be_clickable(locator.EDIT_BTN)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(locator.NIC_DROPDOWN_BTN)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(locator.NIC_OPTION)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(locator.SAVE_BTN)
        ).click()

    # =========================
    # NIC 해제
    # =========================
    def detach_network_interface(self):
        self.wait.until(
            EC.element_to_be_clickable(locator.EDIT_BTN)
        ).click()

        input_el = self.wait.until(
            EC.presence_of_element_located(
                locator.NIC_AUTOCOMPLETE_INPUT
            )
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
