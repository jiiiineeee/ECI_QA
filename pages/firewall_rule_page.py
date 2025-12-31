from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

from pages.base_page import BasePage
from utils import locator


class FirewallRulePage(BasePage):

    def wait_page_loaded(self):
        self.wait.until(
            EC.visibility_of_element_located(locator.ADD_RULE_BTN)
        )

    # -------------------------
    # utils
    # -------------------------
    def _rows(self):
        return self.driver.find_elements(*locator.FIREWALL_RULE_ROWS)

    def get_rule_count(self):
        return len(self._rows())

    def has_rules(self):
        return self.get_rule_count() > 0

    def _open_first_rule_menu(self):
        row = self._rows()[0]
        row.find_element(*locator.RULE_MORE_BTN).click()
        self.wait.until(EC.visibility_of_element_located(locator.RULE_MENU))

    # -------------------------
    # NET-FR-01: 규칙 추가
    # -------------------------
    def add_rule(self, proto, action="ACCEPT"):
        before = self.get_rule_count()

        self.wait.until(
            EC.element_to_be_clickable(locator.ADD_RULE_BTN)
        ).click()

        # proto
        for r in self.wait.until(
            EC.presence_of_all_elements_located(locator.PROTO_RADIOS)
        ):
            if r.get_attribute("value") == proto:
                self.driver.execute_script("arguments[0].click()", r)
                break

        # action
        for a in self.driver.find_elements(*locator.ACTION_RADIOS):
            if a.get_attribute("value") == action:
                self.driver.execute_script("arguments[0].click()", a)
                break

        self.wait.until(
            EC.element_to_be_clickable(locator.RULE_SUBMIT_BTN)
        ).click()

        self.wait.until(lambda d: self.get_rule_count() > before)

    # -------------------------
    # NET-FR-02: 수정
    # -------------------------
    def modify_first_rule(self, proto, action):
        self._open_first_rule_menu()

        self.wait.until(
            EC.element_to_be_clickable(locator.RULE_MENU_EDIT)
        ).click()

        self.wait.until(
            EC.visibility_of_element_located(locator.DIALOG)
        )

        for r in self.driver.find_elements(*locator.PROTO_RADIOS):
            if r.get_attribute("value") == proto:
                self.driver.execute_script("arguments[0].click()", r)
                break

        for a in self.driver.find_elements(*locator.ACTION_RADIOS):
            if a.get_attribute("value") == action:
                self.driver.execute_script("arguments[0].click()", a)
                break

        self.wait.until(
            EC.element_to_be_clickable(locator.RULE_SUBMIT_BTN)
        ).click()

        self.wait.until(
            EC.invisibility_of_element_located(locator.DIALOG)
        )

    # -------------------------
    # NET-FR-03: reorder (1 ↔ 2)
    # -------------------------
    def reorder_first_two_rules(self):
        rows = self._rows()
        assert len(rows) >= 2, "reorder 대상 부족"

        src = rows[0]
        dst = rows[1]

        ActionChains(self.driver) \
            .click_and_hold(src) \
            .pause(0.3) \
            .move_to_element(dst) \
            .pause(0.3) \
            .release() \
            .perform()

        # DOM 안정화
        self.wait.until(lambda d: self.get_rule_count() >= 2)

    # -------------------------
    # NET-FR-04: 삭제
    # -------------------------
    def delete_first_rule(self):
        before = self.get_rule_count()

        self._open_first_rule_menu()

        self.wait.until(
            EC.element_to_be_clickable(locator.RULE_MENU_DELETE)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(locator.CONFIRM_DELETE_BTN)
        ).click()

        self.wait.until(lambda d: self.get_rule_count() < before)
