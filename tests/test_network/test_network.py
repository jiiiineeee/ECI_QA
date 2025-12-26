import os
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from api.network_api import NetworkAPI
from pages.main_page import MainPage
from utils import utils
from dotenv import load_dotenv

from data.network_payloads import (
    allow_all_rule,
    create_public_ip_payload,
    detach_public_ip_payload,
)


class TestNIC:
    @pytest.fixture(autouse=True)
    def setup(self, browser_open):
        self.endpoint = "network_interface"
        self.get_uri = "?skip=0&count=20"
        self.payload = {
            "name": f"team1-test-",
            "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "dr":"false"
        }

    def test_post_nic(self, network_api, create_subnet_uuid):
        try:   
            self.payload["attached_subnet_id"] = create_subnet_uuid
            response = network_api.post_network_api(self.endpoint, **self.payload)
            assert response.status_code == 200, "post 요청 실패" 
            uuid = response.json().get("id")
            network_api.delete_network_api(self.endpoint, uuid)
        except Exception as e:
            raise e

    def test_get_nic(self, network_api):
        response = network_api.get_network_api(endpoint=f"{self.endpoint}{self.get_uri}")
        assert response.status_code == 200, "get 요청 실패"
        ids = response.json()
        assert isinstance(ids,list)



    def test_patch_nic(self, network_api, create_nic_uuid):
        try:
            uuid = create_nic_uuid
            response = network_api.patch_network_api(self.endpoint, uuid, name="team1-test-nic-patched")
            assert response.status_code == 200, "patch 요청 실패"
        except Exception as e:
            raise e

    def test_delete_nic(self, network_api, create_nic_uuid):
        try:
            uuid = create_nic_uuid
            response = network_api.delete_network_api(self.endpoint, uuid)
            assert response.status_code == 200, "delete 요청 실패"
        
        except Exception as e:
            raise e

class TestSubnet:
    @pytest.fixture(autouse=True)
    def setup(self, browser_open):
        self.main = MainPage(browser_open)
        self.endpoint = "subnet"
        self.vn_endpoint = "virtual_network"
        self.get_uri = "?skip=0&count=20"
        self.payload = {
            "name":"team1_test_subnet",
            "purpose":"virtual_machine",
            "network_gw":"192.168.0.1/24",
        }
    
    def test_post_subnet(self, network_api, create_vn_uuid):
        try:
            self.payload["attached_network_id"] = create_vn_uuid
            subnet_response = network_api.post_network_api(self.endpoint, **self.payload)
            assert subnet_response.status_code == 200, "post 요청 실패" 
            uuid = subnet_response.json().get("id")
            network_api.delete_network_api(self.endpoint, uuid)
        
        except Exception as e:
            print("오류 발생 {e}")
            raise e
    
    def test_get_subnet(self, network_api):
        response = network_api.get_network_api(endpoint=f"{self.endpoint}{self.get_uri}")
        assert response.status_code == 200, "get 요청 실패"
        ids = response.json()
        assert isinstance(ids,list)
    
    def test_patch_subnet(self, network_api, create_subnet_uuid, create_vn_uuid):
        try:
            self.payload["attached_network_id"] = create_vn_uuid
            uuid = create_subnet_uuid
            response = network_api.patch_network_api(self.endpoint, uuid, name="team1-sbn-patch-test")
            print(response)
            assert response.status_code == 200, "patch 요청 실패"
        
        except Exception as e:
            print("오류 발생 {e}")
            raise e

    def test_delete_subnet(self, network_api, create_subnet_uuid, create_vn_uuid):
        try:
            self.payload["attached_network_id"] = create_vn_uuid
            uuid = create_subnet_uuid
            response = network_api.delete_network_api(self.endpoint, uuid)
            assert response.status_code == 200, "delete 요청 실패"
        
        except Exception as e:
            print("오류 발생")
            raise e

class TestVN:
    @pytest.fixture(autouse=True)
    def setup(self, browser_open):
        self.main = MainPage(browser_open)
        self.endpoint = "virtual_network"
        self.get_uri = "?skip=0&count=20"
        self.payload = {
            "name":"team1_test_vn",
            "network_cidr":"192.168.0.0/16"
        }
    
    def test_post_vn(self, network_api):
        try:
            response = network_api.post_network_api(self.endpoint, **self.payload)
            if response.status_code not in [200, 201]:
                raise Exception("200 응답 실패")
        except Exception as e:
            raise e
        assert response.status_code == 200
        uuid = response.json().get("id")
        if uuid:
            network_api.delete_network_api(self.endpoint, uuid)
        print(response)

    
    def test_get_vn(self, network_api):
        response = network_api.get_network_api(endpoint=f"{self.endpoint}{self.get_uri}")
        assert response.status_code == 200, "get 요청 실패"
        ids = response.json()
        assert isinstance(ids,list)
    
    def test_patch_vn(self, network_api, create_vn_uuid):
        try:
            vn_id = create_vn_uuid
            response = network_api.patch_network_api(self.endpoint, vn_id)
            assert response.status_code == 200, "patch 요청 실패"
        except Exception as e:
            raise e

    def test_delete_vn(self, network_api, create_vn_uuid):
        try:
            vn_id = create_vn_uuid
            response = network_api.delete_network_api(self.endpoint, vn_id)
            assert response.status_code == 200, "delete 요청 실패"
        except Exception as e:
            raise e
    

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
VNET_ID = os.getenv("VNET_ID")
ZONE_ID = os.getenv("ZONE_ID")

assert BASE_URL, "BASE_URL 누락 (.env 확인)"
assert VNET_ID, "VNET_ID 누락 (.env 확인)"
assert ZONE_ID, "ZONE_ID 누락 (.env 확인)"

BASE_API_URL = f"{BASE_URL}/api/user/resource"


# ======================================================
# helpers
# ======================================================

def virtual_network_url():
    return f"{BASE_API_URL}/network/virtual_network/{VNET_ID}"


def public_ip_url(public_ip_id=None):
    base = f"{BASE_API_URL}/network/public_ip"
    return f"{base}/{public_ip_id}" if public_ip_id else base


def parse_json_or_fail(res, message):
    try:
        return res.json()
    except ValueError:
        pytest.fail(
            f"{message} | status={res.status_code}, body={res.text}"
        )


def patch_firewall_rules(api_client, rules):
    res = api_client.patch(
        virtual_network_url(),
        json={"firewall_rules": rules},
    )
    body = parse_json_or_fail(
        res, "Firewall rule response is not valid JSON"
    )
    return res, body


# ======================================================
# firewall rule tests
# ======================================================

class TestNetFR:
    def test_add_firewall_rule(self, api_client):
        # NET-FR-01 방화벽 규칙 추가 (TCP)
        rule = allow_all_rule()
        rule["proto"] = "TCP"

        res, body = patch_firewall_rules(api_client, [rule])

        assert res.status_code == 200
        assert body.get("id")

    def test_get_firewall_rules(self, api_client):
        # NET-FR-02 방화벽 규칙 조회
        res = api_client.get(virtual_network_url())
        body = parse_json_or_fail(
            res, "Firewall rule get response is not valid JSON"
        )

        assert res.status_code == 200
        rules = body.get("firewall_rules")
        assert isinstance(rules, list)

    def test_modify_firewall_rule(self, api_client):
        # NET-FR-03 방화벽 규칙 수정 (UDP)
        rule = allow_all_rule()
        rule["proto"] = "UDP"

        res, body = patch_firewall_rules(api_client, [rule])

        assert res.status_code == 200
        assert body.get("id")

    def test_reorder_firewall_rules(self, api_client):
        # NET-FR-05 방화벽 규칙 순서 변경
        rule_tcp = allow_all_rule()
        rule_tcp["proto"] = "TCP"

        rule_udp = allow_all_rule()
        rule_udp["proto"] = "UDP"

        res, body = patch_firewall_rules(
            api_client,
            [rule_udp, rule_tcp],
        )

        assert res.status_code == 200
        assert body.get("id")

    def test_delete_firewall_rules(self, api_client):
        # NET-FR-04 방화벽 규칙 삭제
        res, body = patch_firewall_rules(api_client, [])

        assert res.status_code == 200
        assert body.get("id")


# ======================================================
# public ip tests
# ======================================================

class TestNetIP:
    def test_create_public_ip(self, api_client, session_state):
        # NET-IP-01 공인 IP 생성
        res = api_client.post(
            public_ip_url(),
            json=create_public_ip_payload(ZONE_ID),
        )
        body = parse_json_or_fail(
            res, "Public IP create response is not valid JSON"
        )

        assert res.status_code == 200
        session_state["PUBLIC_IP_ID"] = body["id"]

    def test_get_public_ip(self, api_client, session_state):
        # NET-IP-02 공인 IP 조회
        public_ip_id = session_state.get("PUBLIC_IP_ID")
        assert public_ip_id, "PUBLIC_IP_ID 없음"

        res = api_client.get(public_ip_url())
        ip_list = parse_json_or_fail(
            res, "Public IP list response is not valid JSON"
        )

        assert res.status_code == 200
        assert any(ip["id"] == public_ip_id for ip in ip_list)

    def test_modify_public_ip(self, api_client, session_state):
        # NET-IP-03 공인 IP 수정
        public_ip_id = session_state.get("PUBLIC_IP_ID")
        assert public_ip_id, "PUBLIC_IP_ID 없음"

        res = api_client.patch(
            public_ip_url(public_ip_id),
            json=detach_public_ip_payload(),
        )
        body = parse_json_or_fail(
            res, "Public IP modify response is not valid JSON"
        )

        assert res.status_code == 200
        assert body.get("id") == public_ip_id

    def test_delete_public_ip(self, api_client, session_state):
        # NET-IP-04 공인 IP 삭제
        public_ip_id = session_state.get("PUBLIC_IP_ID")
        assert public_ip_id, "PUBLIC_IP_ID 없음"

        res = api_client.delete(public_ip_url(public_ip_id))
        body = parse_json_or_fail(
            res, "Public IP delete response is not valid JSON"
        )

        assert res.status_code == 200
        assert body.get("id") == public_ip_id
