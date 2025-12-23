import os
import pytest
from dotenv import load_dotenv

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
    def test_add_firewall_rule(api_client):  # NET-FR-01
        TestNetFR.patch_firewall_rules(api_client, [
            {
                "proto": "TCP",
                "source": "0.0.0.0/0",
                "destination": "0.0.0.0/0",
                "port": None,
                "port_end": None,
                "action": "ACCEPT",
                "comment": ""
            }
        ])


    @staticmethod
    def test_modify_firewall_rule(api_client):  # NET-FR-02
        TestNetFR.patch_firewall_rules(api_client, [
            {
                "proto": "UDP",
                "source": "0.0.0.0/0",
                "destination": "0.0.0.0/0",
                "port": None,
                "port_end": None,
                "action": "ACCEPT",
                "comment": ""
            }
        ])


    @staticmethod
    @pytest.mark.order(2)
    def test_delete_firewall_rules(api_client):  # NET-FR-03
        TestNetFR.patch_firewall_rules(api_client, [])


    @staticmethod
    @pytest.mark.order(1)
    def test_reorder_firewall_rules(api_client):  # NET-FR-04
        TestNetFR.patch_firewall_rules(api_client, [
            {
                "proto": "UDP",
                "source": "0.0.0.0/0",
                "destination": "0.0.0.0/0",
                "port": None,
                "port_end": None,
                "action": "ACCEPT",
                "comment": ""
            },
            {
                "proto": "TCP",
                "source": "0.0.0.0/0",
                "destination": "0.0.0.0/0",
                "port": None,
                "port_end": None,
                "action": "ACCEPT",
                "comment": ""
            }
        ])


class TestNetIP:

    @staticmethod
    def test_create_public_ip(api_client, session_state):  # NET-IP-01
        url = f"{BASE_API_URL}/network/public_ip"
        res = api_client.post(url, json={
            "zone_id": ZONE_ID,
            "dr": False,
            "ddos": True,
            "tags": {}
        })

        assert res.status_code == 200, res.text
        public_ip_id = res.json().get("id")
        assert public_ip_id, res.text

        session_state["PUBLIC_IP_ID"] = public_ip_id


    @staticmethod
    def test_modify_public_ip(api_client, session_state):  # NET-IP-02
        public_ip_id = session_state.get("PUBLIC_IP_ID")
        assert public_ip_id, "PUBLIC_IP_ID 없음"

        url = f"{BASE_API_URL}/network/public_ip/{public_ip_id}"
        res = api_client.patch(
            url,
            json={"attached_network_interface_id": None}
        )

        assert res.status_code == 200, res.text
        assert res.json().get("id") == public_ip_id


    @staticmethod
    def test_delete_public_ip(api_client, session_state):  # NET-IP-03
        public_ip_id = session_state.get("PUBLIC_IP_ID")
        assert public_ip_id, "PUBLIC_IP_ID 없음"

        url = f"{BASE_API_URL}/network/public_ip/{public_ip_id}"
        res = api_client.delete(url)

        assert res.status_code == 200, res.text