import pytest
from config.config import Config
from pages.firewall_rule_page import FirewallRulePage
from tests.test_network.network_base import ensure_logged_in
from utils.logger import Log


class TestFirewallRuleE2E:

    @pytest.fixture(autouse=True)
    def setup(self, browser):
        self.browser = browser

        # ======================
        # 로그인 보장
        # ======================
        ensure_logged_in(self.browser)

        # ======================
        # 방화벽 룰 페이지 진입
        # ======================
        self.browser.get(
            f"{Config.TEST_URL}/network/virtual-network/{Config.VNET_ID}"
        )

        self.page = FirewallRulePage(self.browser)
        self.page.wait_page_loaded()

    # ======================
    # NET-FR-E2E-01 규칙 추가 (TCP, UDP)
    # ======================
    def test_add_firewall_rule(self):
        before = self.page.get_rule_count()

        self.page.add_rule(proto="TCP", action="ACCEPT")
        assert self.page.get_rule_count() == before + 1

        before = self.page.get_rule_count()

        self.page.add_rule(proto="UDP", action="ACCEPT")
        assert self.page.get_rule_count() == before + 1

    # ======================
    # NET-FR-E2E-02 규칙 조회
    # ======================
    def test_get_firewall_rule(self):
        count = self.page.get_rule_count()
        assert isinstance(count, int)
        assert count >= 2

    # ======================
    # NET-FR-E2E-03 규칙 수정
    # ======================
    def test_modify_firewall_rule(self):
        assert self.page.get_rule_count() >= 1

        self.page.modify_first_rule(
            proto="UDP",
            action="DROP"
        )

    # ======================
    # NET-FR-E2E-04 규칙 순서 변경
    # ======================
    def test_reorder_firewall_rule(self):
        assert self.page.get_rule_count() >= 2

        self.page.reorder_first_two_rules()

    # ======================
    # NET-FR-E2E-05 규칙 삭제
    # ======================
    def test_delete_firewall_rule(self):
        before = self.page.get_rule_count()
        assert before >= 1

        self.page.delete_first_rule()

        assert self.page.get_rule_count() == before - 1
