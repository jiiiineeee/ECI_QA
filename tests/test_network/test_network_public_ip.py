import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config.config import Config
from pages.login_page import LoginPage
from pages.public_ip_page import PublicIPPage


@pytest.mark.e2e
def test_public_ip_full_flow_e2e(browser):
    """
    NET-IP-01 ~ NET-IP-04
    공인 IP 생성 → 조회 → 상세 확인 → 삭제 (E2E)
    """

    # 로그인
    browser.get(Config.LOGIN_URL)
    LoginPage(browser).login()

    WebDriverWait(browser, 10).until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, "[data-testid='sitemapIcon']")
        )
    )

    # Public IP 화면
    browser.get(f"{Config.LOGIN_URL}/network/public-ip")
    public_ip_page = PublicIPPage(browser)
    public_ip_page.wait_page_loaded()

    # NET-IP-01 생성
    public_ip_page.click_create()
    public_ip_page.submit_create_modal()

    created_ip = public_ip_page.get_created_public_ip()
    assert created_ip

    # NET-IP-02 조회
    assert created_ip in browser.page_source

    # NET-IP-03 상세 확인
    assert created_ip.count(".") == 3

    # NET-IP-04 삭제
    public_ip_page.delete_public_ip()

    WebDriverWait(browser, 10).until_not(
        EC.text_to_be_present_in_element(
            (By.TAG_NAME, "body"),
            created_ip
        )
    )
