import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config.config import Config
from pages.login_page import LoginPage


# ================================
# locators (E2E 전용)
# ================================

ADD_RULE_BTN = (By.CSS_SELECTOR, "button svg[data-testid='AddIcon']")
PROTO_RADIOS = (By.CSS_SELECTOR, "input[name='proto']")
ACTION_RADIOS = (By.CSS_SELECTOR, "input[name='action']")
RULE_SUBMIT_BTN = (By.CSS_SELECTOR, "div.MuiDialogActions-root button.MuiButton-containedPrimary")
RULE_ROW = (By.CSS_SELECTOR, "div.MuiPaper-root")
DELETE_BTN = (By.CSS_SELECTOR, "button.MuiButton-outlinedError")
CONFIRM_DELETE_BTN = (By.CSS_SELECTOR, "div.MuiDialogActions-root button.MuiButton-containedError")
NO_RULE_TEXT = (By.CSS_SELECTOR, "p.MuiTypography-body1")


@pytest.mark.e2e
def test_firewall_rule_full_flow_e2e(browser):
    """
    NET-FR-01 ~ NET-FR-04
    방화벽 규칙 생성 → 조회 → 삭제
    """

    # 로그인
    browser.get(Config.LOGIN_URL)
    LoginPage(browser).login()

    WebDriverWait(browser, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "[data-testid='sitemapIcon']"))
    )

    # 가상 네트워크 상세 진입
    browser.get(f"{Config.LOGIN_URL}/network/virtual-network/{Config.VNET_ID}")

    wait = WebDriverWait(browser, 10)

    # ===============================
    # NET-FR-01 방화벽 규칙 생성
    # ===============================

    wait.until(EC.element_to_be_clickable(ADD_RULE_BTN)).click()

    # 프로토콜 TCP 선택
    for radio in browser.find_elements(*PROTO_RADIOS):
        if radio.get_attribute("value") == "TCP":
            browser.execute_script("arguments[0].click();", radio)
            break
    else:
        assert False, "PROTO TCP 선택 실패"

    # 액션 ACCEPT 선택
    for radio in browser.find_elements(*ACTION_RADIOS):
        if radio.get_attribute("value") == "ACCEPT":
            browser.execute_script("arguments[0].click();", radio)
            break
    else:
        assert False, "ACTION ACCEPT 선택 실패"

    wait.until(EC.element_to_be_clickable(RULE_SUBMIT_BTN)).click()

    # ===============================
    # NET-FR-02 방화벽 규칙 조회
    # ===============================

    wait.until(EC.presence_of_element_located(RULE_ROW))
    assert len(browser.find_elements(*RULE_ROW)) > 0

    # ===============================
    # NET-FR-04 방화벽 규칙 삭제
    # ===============================

    wait.until(EC.element_to_be_clickable(DELETE_BTN)).click()
    wait.until(EC.element_to_be_clickable(CONFIRM_DELETE_BTN)).click()

    # 삭제 후 빈 상태 확인
    wait.until(EC.presence_of_element_located(NO_RULE_TEXT))
    assert "없습니다" in browser.find_element(*NO_RULE_TEXT).text
