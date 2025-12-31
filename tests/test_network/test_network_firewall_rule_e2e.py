import pytest

from config.config import Config
from pages.firewall_rule_page import FirewallRulePage
from tests.test_network.network_base import ensure_logged_in


@pytest.mark.e2e
def test_firewall_rule_full_flow_e2e(browser):

    # ======================
    # NET-FR-E2E-00 로그인 보장
    # ======================
    ensure_logged_in(browser)

    # ======================
    # NET-FR-E2E-01 방화벽 룰 페이지 진입
    # ======================
    browser.get(
        f"{Config.LOGIN_URL}/network/virtual-network/{Config.VNET_ID}"
    )

    page = FirewallRulePage(browser)
    page.wait_page_loaded()

    # ======================
    # NET-FR-E2E-02 규칙 추가 (TCP / ACCEPT)
    # ======================
    page.add_rule(proto="TCP", action="ACCEPT")
    assert page.has_rules()

    # ======================
    # NET-FR-E2E-03 규칙 수정 (UDP / DROP)
    # ======================
    page.modify_first_rule(proto="UDP", action="DROP")

    # ======================
    # NET-FR-E2E-04 규칙 삭제
    # ======================
    page.delete_first_rule()
