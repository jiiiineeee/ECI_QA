import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config.config import Config
from pages.login_page import LoginPage
from pages.public_ip_page import PublicIPPage
from utils import locator


@pytest.mark.e2e
def test_public_ip_full_flow_e2e(browser):
    wait = WebDriverWait(browser, 20)

    # 1. 로그인
    browser.get(Config.LOGIN_URL)
    LoginPage(browser).login()
    wait.until(EC.visibility_of_element_located(locator.PROFILE_BTN))

    # 2. 공인 IP 리스트
    browser.get(f"{Config.LOGIN_URL}/network/public-ip")
    page = PublicIPPage(browser)
    page.wait_page_loaded()

    # 3. 생성
    created_ip = page.create_public_ip_and_get_new_ip()

    # 4. 상세 진입
    page.open_public_ip_by_ip(created_ip)

    # 5. 수정 1회: NIC 연결
    page.attach_network_interface()

    # 6. 수정 2회: NIC 해제
    page.detach_network_interface()

    # 7. 삭제
    page.delete_public_ip()
