import pytest

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.public_ip_page import PublicIPPage
from config.config import Config


@pytest.mark.e2e
def test_public_ip_full_flow_e2e(browser):
    wait = WebDriverWait(browser, 15)

    # =========================
    # 1. 로그인
    # =========================
    browser.get(Config.LOGIN_URL)
    LoginPage(browser).login()

    wait.until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, "[data-testid='sitemapIcon']")
        )
    )

    # =========================
    # 2. 공인 IP 리스트 페이지 진입
    # =========================
    browser.get(f"{Config.LOGIN_URL}/network/public-ip")

    page = PublicIPPage(browser)
    page.wait_page_loaded()

    # =========================
    # 3. NET-IP-01 생성
    # =========================
    page.click_create()
    page.submit_create_modal()

    # 생성 완료(카드 생성) 대기
    page.wait_public_ip_created()

    # =========================
    # 4. NET-IP-02 리스트 조회
    # =========================
    cards = wait.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "div.MuiPaper-root")
        )
    )
    assert cards, "공인 IP 리스트 조회 실패 (카드 없음)"

    # =========================
    # 5. NET-IP-03 상세 페이지 진입
    # =========================
    # 가장 최근 생성된 카드 클릭
    first_card = cards[0]
    browser.execute_script(
        "arguments[0].scrollIntoView(true);", first_card
    )
    first_card.click()

    # 상세 페이지 URL 확인
    wait.until(
        EC.url_matches(r".*/network/public-ip/.+")
    )

    # =========================
    # 6. 수정 / 삭제 버튼 존재 여부 확인
    # =========================
    delete_button = wait.until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, "button.MuiButton-outlinedError")
        )
    )

    assert delete_button.is_displayed(), "상세 페이지에 삭제 버튼이 보이지 않음"
