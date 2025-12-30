import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config.config import Config
from pages.public_ip_page import PublicIPPage
from tests.test_network.network_base import ensure_logged_in


@pytest.mark.e2e
def test_public_ip_full_flow_e2e(browser):
    wait = WebDriverWait(browser, 20)

    # ======================
    # 1. 로그인 보장
    # ======================
    ensure_logged_in(browser)

    # ======================
    # 2. 공인 IP 리스트 이동
    # ======================
    browser.get(f"{Config.LOGIN_URL}/network/public-ip")
    page = PublicIPPage(browser)
    page.wait_page_loaded()

    # ======================
    # 3. 생성 + 방금 생성된 IP 확보
    # ======================
    created_ip = page.create_public_ip_and_get_new_ip()

    # ======================
    # 4. 방금 생성한 IP 상세 진입
    # ======================
    page.open_public_ip_by_ip(created_ip)

    # ======================
    # 5. 수정 1회차 → NIC 연결
    # ======================
    page.attach_network_interface()

    # ======================
    # 6. 수정 2회차 → NIC 해제
    # ======================
    page.detach_network_interface()

    # ======================
    # 7. 삭제
    # ======================
    page.delete_public_ip()
