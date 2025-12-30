import pytest
from selenium.webdriver.support.ui import WebDriverWait

from config.config import Config
from pages.firewall_rule_page import FirewallRulePage
from tests.test_network.network_base import ensure_logged_in


@pytest.mark.e2e
def test_firewall_rule_full_flow_e2e(browser):
    # 1. 로그인
    ensure_logged_in(browser)

    # 2. 가상 네트워크 상세 페이지 이동 (중요)
    browser.get(
        f"{Config.LOGIN_URL}/network/virtual-network/{Config.VNET_ID}"
    )

    page = FirewallRulePage(browser)
    page.wait_page_loaded()

    # 3. 규칙 추가 전 개수
    before_count = page.get_rule_count()

    # 4. 규칙 추가 (ALL / ACCEPT)
    page.click_add_rule()
    page.select_protocol()
    page.select_action()
    page.submit_rule_modal()

    page.wait_rule_created(before_count)

    # 5. 규칙 삭제
    page.delete_first_rule()
