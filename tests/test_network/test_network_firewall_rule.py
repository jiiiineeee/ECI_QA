import os
import pytest
from dotenv import load_dotenv

from data.network_payloads import allow_all_rule

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
VNET_ID = os.getenv("VNET_ID")

assert BASE_URL, "BASE_URL 누락 (.env 확인)"
assert VNET_ID, "VNET_ID 누락 (.env 확인)"

BASE_API_URL = f"{BASE_URL}/api/user/resource"


# ======================================================
# helpers
# ======================================================

def virtual_network_url():
    return f"{BASE_API_URL}/network/virtual_network/{VNET_ID}"


def parse_json_or_fail(res, message):
    try:
        return res.json()
    except ValueError:
        pytest.fail(
            f"{message} | status={res.status_code}, body={res.text}"
        )


def patch_firewall_rules(api_client, rules):
    """
    PATCH는 상태 변경만 담당
    응답 body에 firewall_rules가 없을 수 있음
    """
    res = api_client.patch(
        virtual_network_url(),
        json={"firewall_rules": rules},
    )
    body = res.json() if res.content else {}
    return res, body


def get_firewall_rules(api_client):
    """
    실제 firewall_rules 검증은 항상 GET으로
    """
    res = api_client.get(virtual_network_url())
    body = parse_json_or_fail(res, "Firewall rule GET failed")
    return res, body.get("firewall_rules", [])


# ======================================================
# firewall rule tests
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
