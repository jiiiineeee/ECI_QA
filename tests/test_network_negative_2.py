# tests/test_network_negative_2.py
import os
import pytest
import requests
from dotenv import load_dotenv

from data.firewall_rules import INVALID_FIREWALL_RULE_CASES
from data.public_ip_payloads import INVALID_PUBLIC_IP_CASES

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
VNET_ID = os.getenv("VNET_ID")
ZONE_ID = os.getenv("ZONE_ID")
ATTACHED_PUBLIC_IP_ID = os.getenv("ATTACHED_PUBLIC_IP_ID")

assert BASE_URL
assert VNET_ID
assert ZONE_ID

BASE_API_URL = f"{BASE_URL}/api/user/resource"


class TestNetwork401:  
    # 401 Unauthorized - Authorization 헤더는 있으나 Bearer 스킴이 아님
    def test_firewall_rule_401_not_bearer(self):
        url = f"{BASE_API_URL}/network/virtual_network/{VNET_ID}"

        res = requests.patch(
            url,
            headers={"Authorization": "Basic abc"},
            json={"firewall_rules": []},
        )

        assert res.status_code == 401
        assert res.json()["detail"] == "Not authenticated"


class TestNetwork403:  
    # 403 Forbidden - 만료되었거나 유효하지 않은 Bearer 토큰
    def test_firewall_rule_403_expired_token(self):
        token = os.getenv("EXPIRED_API_TOKEN")
        assert token, "EXPIRED_API_TOKEN 필요"

        url = f"{BASE_API_URL}/network/virtual_network/{VNET_ID}"

        res = requests.patch(
            url,
            headers={"Authorization": f"Bearer {token}"},
            json={"firewall_rules": []},
        )

        assert res.status_code == 403
        assert res.json()["code"] in {
            "expired_token",
            "no_matched_session",
            "wrong_token_format",
        }


class TestNetwork404:  
    # 404 Not Found - 존재하지 않는 API 경로 또는 리소스
    def test_firewall_rule_404_wrong_url(self, api_client):
        url = f"{BASE_API_URL}/network/virtual_net/{VNET_ID}"

        res = api_client.get(url)

        assert res.status_code == 404

    def test_public_ip_404_wrong_url(self, api_client):
        url = f"{BASE_API_URL}/network/public-ip"

        res = api_client.get(url)

        assert res.status_code == 404


class TestNetwork409:  
    # 409 Conflict - 다른 리소스에 연결된 상태라 삭제 불가
    def test_delete_attached_public_ip_409(self, api_client):
        attached_ip_id = os.getenv("ATTACHED_PUBLIC_IP_ID")
        assert attached_ip_id, "ATTACHED_PUBLIC_IP_ID 필요"

        url = f"{BASE_API_URL}/network/public_ip/{attached_ip_id}"
        res = api_client.delete(url)

        assert res.status_code == 409

        body = res.json()

        conflict_code = (
            body.get("cause", {}).get("code")
            or body.get("code")
        )

        assert conflict_code in {
            "network_interface_attached",
            "unexpected_status",
        }


class TestNetwork422:  
    # 422 Unprocessable Entity - 요청 바디 유효성 검증 실패 (필수 값 누락/형식 오류)
    @pytest.mark.parametrize(
        "payload, expected_code",
        INVALID_FIREWALL_RULE_CASES,
    )
    def test_firewall_rule_422(self, api_client, payload, expected_code):
        url = f"{BASE_API_URL}/network/virtual_network/{VNET_ID}"
        res = api_client.patch(url, json=payload)

        assert res.status_code == 422
        assert res.json()["code"] == expected_code

    @pytest.mark.parametrize(
        "payload, expected_code",
        INVALID_PUBLIC_IP_CASES,
    )
    def test_public_ip_422(self, api_client, payload, expected_code):
        url = f"{BASE_API_URL}/network/public_ip"

        if isinstance(payload, str):
            res = api_client.post(
                url,
                data=payload,
                headers={"Content-Type": "application/json"},
            )
        else:
            res = api_client.post(url, json=payload)

        assert res.status_code == 422
        assert res.json()["code"] == expected_code
