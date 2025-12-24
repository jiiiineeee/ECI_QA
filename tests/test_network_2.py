# tests/test_network_2.py
import os
import pytest
from dotenv import load_dotenv

from data.firewall_rules import allow_all_tcp, allow_all_udp
from data.public_ip_payloads import (
    create_public_ip_payload,
    detach_public_ip_payload,
)

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
VNET_ID = os.getenv("VNET_ID")
ZONE_ID = os.getenv("ZONE_ID")

assert BASE_URL, "BASE_URL 누락 (.env 확인)"
assert VNET_ID, "VNET_ID 누락 (.env 확인)"
assert ZONE_ID, "ZONE_ID 누락 (.env 확인)"

BASE_API_URL = f"{BASE_URL}/api/user/resource"


# ---------- helpers ----------

def virtual_network_url():
    return f"{BASE_API_URL}/network/virtual_network/{VNET_ID}"


def public_ip_url(public_ip_id=None):
    base = f"{BASE_API_URL}/network/public_ip"
    return f"{base}/{public_ip_id}" if public_ip_id else base


def parse_json_or_fail(res, message):
    try:
        return res.json()
    except ValueError:
        pytest.fail(f"{message} | status={res.status_code}, body={res.text}")


def patch_firewall_rules(api_client, rules):
    res = api_client.patch(
        virtual_network_url(),
        json={"firewall_rules": rules},
    )
    body = parse_json_or_fail(res, "Firewall rule response is not valid JSON")
    return res, body


# ---------- firewall rule tests ----------

class TestNetFR:
    def test_add_firewall_rule(self, api_client):
        # NET-FR-01 방화벽 규칙 추가
        res, body = patch_firewall_rules(api_client, [allow_all_tcp()])

        assert res.status_code == 200, res.text
        assert body.get("id"), body

    def test_get_firewall_rules(self, api_client):
        # NET-FR-02 방화벽 규칙 조회
        res = api_client.get(virtual_network_url())
        body = parse_json_or_fail(res, "Firewall rule get response is not valid JSON")

        assert res.status_code == 200, res.text
        rules = body.get("firewall_rules")
        assert isinstance(rules, list), body
        assert len(rules) >= 1, body

    def test_modify_firewall_rule(self, api_client):
        # NET-FR-03 방화벽 규칙 수정
        res, body = patch_firewall_rules(api_client, [allow_all_udp()])

        assert res.status_code == 200, res.text
        assert body.get("id"), body

    def test_reorder_firewall_rules(self, api_client):
        # NET-FR-05 방화벽 규칙 순서 변경
        res, body = patch_firewall_rules(
            api_client,
            [allow_all_udp(), allow_all_tcp()],
        )

        assert res.status_code == 200, res.text
        assert body.get("id"), body

    def test_delete_firewall_rules(self, api_client):
        # NET-FR-04 방화벽 규칙 삭제
        res, body = patch_firewall_rules(api_client, [])

        assert res.status_code == 200, res.text
        assert body.get("id"), body


# ---------- public ip tests ----------

class TestNetIP:
    def test_create_public_ip(self, api_client, session_state):
        # NET-IP-01 공인 IP 생성
        res = api_client.post(
            public_ip_url(),
            json=create_public_ip_payload(ZONE_ID),
        )
        body = parse_json_or_fail(res, "Public IP create response is not valid JSON")

        assert res.status_code == 200, res.text
        public_ip_id = body.get("id")
        assert public_ip_id, body

        session_state["PUBLIC_IP_ID"] = public_ip_id

    def test_get_public_ip(self, api_client, session_state):
        # NET-IP-02 공인 IP 조회
        public_ip_id = session_state.get("PUBLIC_IP_ID")
        assert public_ip_id, "PUBLIC_IP_ID 없음"

        res = api_client.get(public_ip_url())
        ip_list = parse_json_or_fail(res, "Public IP list response is not valid JSON")

        assert res.status_code == 200, res.text
        assert isinstance(ip_list, list), ip_list

        matched = next(
            (ip for ip in ip_list if ip.get("id") == public_ip_id),
            None,
        )
        assert matched is not None, ip_list
        assert matched.get("status") == "active", matched

    def test_modify_public_ip(self, api_client, session_state):
        # NET-IP-03 공인 IP 수정
        public_ip_id = session_state.get("PUBLIC_IP_ID")
        assert public_ip_id, "PUBLIC_IP_ID 없음"

        res = api_client.patch(
            public_ip_url(public_ip_id),
            json=detach_public_ip_payload(),
        )
        body = parse_json_or_fail(res, "Public IP modify response is not valid JSON")

        assert res.status_code == 200, res.text
        assert body.get("id") == public_ip_id, body

    def test_delete_public_ip(self, api_client, session_state):
        # NET-IP-04 공인 IP 삭제
        public_ip_id = session_state.get("PUBLIC_IP_ID")
        assert public_ip_id, "PUBLIC_IP_ID 없음"

        res = api_client.delete(public_ip_url(public_ip_id))
        body = parse_json_or_fail(res, "Public IP delete response is not valid JSON")

        assert res.status_code == 200, res.text
        assert body.get("id") == public_ip_id, body
