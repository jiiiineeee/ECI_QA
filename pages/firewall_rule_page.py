from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

from pages.base_page import BasePage
from utils import locator


class FirewallRulePage(BasePage):

    # =========================
    # 공통: 페이지 로드 대기
    # =========================
    def wait_page_loaded(self):
        self.wait.until(
            EC.visibility_of_element_located(locator.ADD_RULE_BTN)
        )

    # =========================
    # 내부 util
    # =========================
    def _get_rule_rows(self):
        return self.driver.find_elements(*locator.FIREWALL_RULE_ROWS)

    def get_rule_count(self):
        return len(self._get_rule_rows())

    def _open_first_rule_menu(self):
        row = self._get_rule_rows()[0]
        more_btn = row.find_element(*locator.RULE_MORE_BTN)
        more_btn.click()

        self.wait.until(
            EC.visibility_of_element_located(locator.RULE_MENU)
        )

    # =========================
    # NET-FR-01: 규칙 추가
    # =========================
    def add_rule(self, proto="TCP", action="ACCEPT"):
        before = self.get_rule_count()

        self.wait.until(
            EC.element_to_be_clickable(locator.ADD_RULE_BTN)
        ).click()

        # 프로토콜 선택
        radios = self.wait.until(
            EC.presence_of_all_elements_located(locator.PROTO_RADIOS)
        )
        for r in radios:
            if r.get_attribute("value") == proto:
                self.driver.execute_script("arguments[0].click()", r)
                break

        # 액션 선택
        actions = self.driver.find_elements(*locator.ACTION_RADIOS)
        for a in actions:
            if a.get_attribute("value") == action:
                self.driver.execute_script("arguments[0].click()", a)
                break

        # 저장
        self.wait.until(
            EC.element_to_be_clickable(locator.RULE_SUBMIT_BTN)
        ).click()

        # 행 증가 확인
        self.wait.until(lambda d: self.get_rule_count() > before)

    # =========================
    # NET-FR-02: 규칙 조회
    # =========================
    def has_rules(self):
        return self.get_rule_count() > 0

    # =========================
    # NET-FR-03: 규칙 수정
    # =========================
    def modify_first_rule(self, proto="UDP", action="DROP"):
        self._open_first_rule_menu()

        self.wait.until(
            EC.element_to_be_clickable(locator.RULE_MENU_EDIT)
        ).click()

        # 수정 모달 대기
        self.wait.until(
            EC.visibility_of_element_located(locator.DIALOG)
        )

        # 프로토콜 수정
        radios = self.driver.find_elements(*locator.PROTO_RADIOS)
        for r in radios:
            if r.get_attribute("value") == proto:
                self.driver.execute_script("arguments[0].click()", r)
                break

        # 액션 수정
        actions = self.driver.find_elements(*locator.ACTION_RADIOS)
        for a in actions:
            if a.get_attribute("value") == action:
                self.driver.execute_script("arguments[0].click()", a)
                break

        # 저장
        self.wait.until(
            EC.element_to_be_clickable(locator.RULE_SUBMIT_BTN)
        ).click()

        # 모달 닫힘 대기
        self.wait.until(
            EC.invisibility_of_element_located(locator.DIALOG)
        )

    # =========================
    # NET-FR-04: 규칙 삭제
    # =========================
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
