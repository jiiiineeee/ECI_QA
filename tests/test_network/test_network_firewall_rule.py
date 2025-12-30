import pytest
from data.network_payloads import allow_all_rule

from tests.test_network.network_base import (
    patch_firewall_rules,
    get_firewall_rules,
)


# ======================================================
# Firewall Rule Tests
# ======================================================

class TestNetFR:

    def test_add_firewall_rule(self, api_client):
        # NET-FR-01 방화벽 규칙 추가 (TCP)
        rule = allow_all_rule()
        rule["proto"] = "TCP"

        res, _ = patch_firewall_rules(api_client, [rule])
        assert res.status_code == 200

        res, rules = get_firewall_rules(api_client)
        assert res.status_code == 200
        assert len(rules) == 1
        assert rules[0]["proto"] == "TCP"
        assert rules[0]["action"] == "ACCEPT"

    def test_get_firewall_rules(self, api_client):
        # NET-FR-02 방화벽 규칙 조회
        rule = allow_all_rule()
        rule["proto"] = "TCP"

        patch_firewall_rules(api_client, [rule])

        res, rules = get_firewall_rules(api_client)
        assert res.status_code == 200
        assert isinstance(rules, list)
        assert len(rules) == 1

    def test_modify_firewall_rule(self, api_client):
        # NET-FR-03 방화벽 규칙 수정 (UDP)
        rule = allow_all_rule()
        rule["proto"] = "UDP"

        res, _ = patch_firewall_rules(api_client, [rule])
        assert res.status_code == 200

        res, rules = get_firewall_rules(api_client)
        assert rules[0]["proto"] == "UDP"

    def test_reorder_firewall_rules(self, api_client):
        # NET-FR-05 방화벽 규칙 순서 변경
        rule_tcp = allow_all_rule()
        rule_tcp["proto"] = "TCP"

        rule_udp = allow_all_rule()
        rule_udp["proto"] = "UDP"

        res, _ = patch_firewall_rules(
            api_client,
            [rule_udp, rule_tcp],
        )
        assert res.status_code == 200

        res, rules = get_firewall_rules(api_client)
        assert rules[0]["proto"] == "UDP"
        assert rules[1]["proto"] == "TCP"

    def test_delete_firewall_rules(self, api_client):
        # NET-FR-04 방화벽 규칙 삭제
        res, _ = patch_firewall_rules(api_client, [])
        assert res.status_code == 200

        res, rules = get_firewall_rules(api_client)
        assert rules == []
