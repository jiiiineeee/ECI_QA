from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from utils import locator


class FirewallRulePage(BasePage):

    def wait_page_loaded(self):
        self.wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "h5.MuiTypography-h5")
            )
        )

    def click_add_rule(self):
        self.wait.until(
            EC.element_to_be_clickable(locator.FIRST_ADD_RULE_BTN)
        ).click()

        # 모달 열림 대기
        self.wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "div.MuiDialogContent-root")
            )
        )

    def _select_radio(self, radios, value, label):
        for r in radios:
            if r.is_displayed() and r.get_attribute("value") == value:
                self.driver.execute_script("arguments[0].click();", r)
                return
        raise AssertionError(f"{label} {value} 선택 실패")

    def select_proto(self, value="TCP"):
        radios = self.driver.find_elements(*locator.PROTO_RADIOS)
        self._select_radio(radios, value, "PROTO")

    def select_action(self, value="ACCEPT"):
        radios = self.driver.find_elements(*locator.ACTION_RADIOS)
        self._select_radio(radios, value, "ACTION")

    def submit_rule(self):
        self.wait.until(
            EC.element_to_be_clickable(locator.RULE_SUBMIT_BTN)
        ).click()

    def rule_exists(self):
        return len(
            self.driver.find_elements(By.CSS_SELECTOR, "div.MuiPaper-root")
        ) > 0

    def delete_rule(self):
        self.wait.until(
            EC.element_to_be_clickable(locator.DELETE_BTN)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(locator.CONFIRM_DELETE_BTN)
        ).click()

    def is_rule_empty(self):
        texts = self.driver.find_elements(*locator.NO_RULE_TEXT)
        return any("설정된 방화벽 규칙이 없습니다" in t.text for t in texts)
