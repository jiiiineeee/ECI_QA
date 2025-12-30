from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage
from utils import locator


class FirewallRulePage(BasePage):

    def wait_page_loaded(self):
        # "규칙 추가" 버튼이 보이면 페이지 로드 완료
        self.wait.until(
            EC.visibility_of_element_located(locator.FIREWALL_ADD_RULE_BTN)
        )

    def get_rule_count(self) -> int:
        rows = self.driver.find_elements(*locator.FIREWALL_RULE_ROWS)
        return len(rows)

    def click_add_rule(self):
        # svg(AddIcon) → 부모 button 클릭
        add_icon = self.wait.until(
            EC.element_to_be_clickable(locator.FIREWALL_ADD_RULE_BTN)
        )
        add_icon.find_element(By.XPATH, "./ancestor::button").click()

    def select_protocol(self):
        radios = self.wait.until(
            EC.presence_of_all_elements_located(locator.PROTO_RADIOS)
        )
        # 첫 번째 = ALL
        radios[0].click()

    def select_action(self):
        radios = self.wait.until(
            EC.presence_of_all_elements_located(locator.ACTION_RADIOS)
        )
        # ACCEPT
        radios[0].click()

    def submit_rule_modal(self):
        self.wait.until(
            EC.element_to_be_clickable(locator.RULE_SUBMIT_BTN)
        ).click()

    def wait_rule_created(self, before_count: int, timeout=20):
        WebDriverWait(self.driver, timeout).until(
            lambda d: len(d.find_elements(*locator.FIREWALL_RULE_ROWS)) == before_count + 1
        )

    def delete_first_rule(self):
        rows = self.wait.until(
            EC.presence_of_all_elements_located(locator.FIREWALL_RULE_ROWS)
        )

        # 첫 번째 규칙의 "..." 버튼
        more_btn = rows[0].find_element(
            By.CSS_SELECTOR,
            "button[data-testid='MoreVertIcon'], button svg[data-testid='MoreVertIcon']"
        )
        more_btn.find_element(By.XPATH, "./ancestor::button").click()

        # 삭제 클릭
        self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//li[.//text()='삭제']")
            )
        ).click()
