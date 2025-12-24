# tests/test_network_2.py
import os
import pytest
from dotenv import load_dotenv

from data.firewall_rules import allow_all_tcp, allow_all_udp
from data.public_ip_payloads import create_public_ip_payload, detach_public_ip_payload

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
VNET_ID = os.getenv("VNET_ID")
ZONE_ID = os.getenv("ZONE_ID")

assert BASE_URL, "BASE_URL 누락 (.env 확인)"
assert VNET_ID, "VNET_ID 누락 (.env 확인)"
assert ZONE_ID, "ZONE_ID 누락 (.env 확인)"

BASE_API_URL = f"{BASE_URL}/api/user/resource"


class TestNetFR:
    @staticmethod
    def patch_firewall_rules(api_client, rules):
        url = f"{BASE_API_URL}/network/virtual_network/{VNET_ID}"
        res = api_client.patch(url, json={"firewall_rules": rules})

        assert res.status_code == 200, res.text
        assert res.json().get("id"), res.text

    @staticmethod
    def test_add_firewall_rule(api_client):  
        # NET-FR-01 방화벽 규칙 추가
        TestNetFR.patch_firewall_rules(api_client, [allow_all_tcp()])

    @staticmethod
    def test_get_firewall_rules(api_client):  
        # NET-FR-02 방화벽 규칙 조회
        url = f"{BASE_API_URL}/network/virtual_network/{VNET_ID}"
        res = api_client.get(url)

        assert res.status_code == 200, res.text
        rules = res.json().get("firewall_rules")
        assert isinstance(rules, list), res.text
        assert len(rules) >= 1, res.text

    @staticmethod
    def test_modify_firewall_rule(api_client):  
        # NET-FR-03 방화벽 규칙 수정
        TestNetFR.patch_firewall_rules(api_client, [allow_all_udp()])

    @staticmethod
    def test_reorder_firewall_rules(api_client):  
        # NET-FR-05 방화벽 규칙 순서 변경
        TestNetFR.patch_firewall_rules(api_client, [allow_all_udp(), allow_all_tcp()])

    @staticmethod
    def test_delete_firewall_rules(api_client):  
        # NET-FR-04 방화벽 규칙 삭제
        TestNetFR.patch_firewall_rules(api_client, [])


class TestNetIP:
    @staticmethod
    def test_create_public_ip(api_client, session_state):  
        # NET-IP-01 공인 IP 생성
        url = f"{BASE_API_URL}/network/public_ip"
        res = api_client.post(url, json=create_public_ip_payload(ZONE_ID))

        assert res.status_code == 200, res.text
        public_ip_id = res.json().get("id")
        assert public_ip_id, res.text

        session_state["PUBLIC_IP_ID"] = public_ip_id

    @staticmethod
    def test_get_public_ip(api_client, session_state):  
        # NET-IP-02 공인 IP 조회
        public_ip_id = session_state.get("PUBLIC_IP_ID")
        assert public_ip_id, "PUBLIC_IP_ID 없음"

        url = f"{BASE_API_URL}/network/public_ip"
        res = api_client.get(url)

        assert res.status_code == 200, res.text
        ip_list = res.json()
        assert isinstance(ip_list, list), res.text

        matched = next((ip for ip in ip_list if ip.get("id") == public_ip_id), None)
        assert matched is not None, "생성한 공인 IP가 조회 결과에 없음"
        assert matched.get("status") == "active", matched

    @staticmethod
    def test_modify_public_ip(api_client, session_state):  
        # NET-IP-03 공인 IP 수정
        public_ip_id = session_state.get("PUBLIC_IP_ID")
        assert public_ip_id, "PUBLIC_IP_ID 없음"

        url = f"{BASE_API_URL}/network/public_ip/{public_ip_id}"
        res = api_client.patch(url, json=detach_public_ip_payload())

        assert res.status_code == 200, res.text
        assert res.json().get("id") == public_ip_id, res.text

    @staticmethod
    def test_delete_public_ip(api_client, session_state):  
        # NET-IP-04 공인 IP 삭제
        public_ip_id = session_state.get("PUBLIC_IP_ID")
        assert public_ip_id, "PUBLIC_IP_ID 없음"

        url = f"{BASE_API_URL}/network/public_ip/{public_ip_id}"
        res = api_client.delete(url)

        assert res.status_code == 200, res.text
