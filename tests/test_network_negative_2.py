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

assert BASE_URL
assert VNET_ID
assert ZONE_ID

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
        pytest.fail(
            f"{message} | status={res.status_code}, body={res.text}"
        )


# ---------- 401 ----------

class TestNetwork401:
    # 401 Unauthorized - Authorization 헤더는 있으나 Bearer 스킴이 아님
    def test_firewall_rule_401(self):
        url = virtual_network_url()

        res = requests.patch(
            url,
            headers={"Authorization": "Basic abc"},
            json={"firewall_rules": []},
        )

        body = parse_json_or_fail(res, "401 response is not valid JSON")

        assert res.status_code == 401
        assert body.get("detail") == "Not authenticated", body


# ---------- 403 ----------

class TestNetwork403:
    # 403 Forbidden - 만료되었거나 유효하지 않은 Bearer 토큰
    def test_firewall_rule_403(self):
        token = os.getenv("EXPIRED_API_TOKEN")
        assert token, "EXPIRED_API_TOKEN 필요"

        url = virtual_network_url()

        res = requests.patch(
            url,
            headers={"Authorization": f"Bearer {token}"},
            json={"firewall_rules": []},
        )

        body = parse_json_or_fail(res, "403 response is not valid JSON")

        assert res.status_code == 403
        assert body.get("code") in {
            "expired_token",
            "no_matched_session",
            "wrong_token_format",
        }, body


# ---------- 404 ----------

class TestNetwork404:
    # 404 Not Found - 존재하지 않는 API 경로 또는 리소스
    def test_firewall_rule_404(self, api_client):
        # 일부러 잘못된 경로
        url = f"{BASE_API_URL}/network/virtual_net/{VNET_ID}"

        res = api_client.get(url)

        assert res.status_code == 404

    def test_public_ip_404(self, api_client):
        # 일부러 잘못된 경로
        url = f"{BASE_API_URL}/network/public-ip"

        res = api_client.get(url)

        assert res.status_code == 404


# ---------- 409 ----------

class TestNetwork409:
    # 409 Conflict - 다른 리소스에 연결된 상태라 삭제 불가
    def test_delete_attached_public_ip_409(self, api_client):
        attached_ip_id = os.getenv("ATTACHED_PUBLIC_IP_ID")
        assert attached_ip_id, "ATTACHED_PUBLIC_IP_ID 필요"

        res = api_client.delete(public_ip_url(attached_ip_id))
        body = parse_json_or_fail(res, "409 response is not valid JSON")

        assert res.status_code == 409

        conflict_code = (
            body.get("cause", {}).get("code")
            or body.get("code")
        )

        assert conflict_code in {
            "network_interface_attached",
            "unexpected_status",
        }, body


# ---------- 422 ----------

class TestNetwork422:
    # 422 Unprocessable Entity - 요청 바디 유효성 검증 실패
    @pytest.mark.parametrize(
        "payload, expected_code",
        INVALID_FIREWALL_RULE_CASES,
    )
    def test_firewall_rule_422(self, api_client, payload, expected_code):
        res = api_client.patch(
            virtual_network_url(),
            json=payload,
        )
        body = parse_json_or_fail(res, "422 firewall response is not valid JSON")

        assert res.status_code == 422
        assert body.get("code") == expected_code, body

    @pytest.mark.parametrize(
        "payload, expected_code",
        INVALID_PUBLIC_IP_CASES,
    )
    def test_public_ip_422(self, api_client, payload, expected_code):
        if isinstance(payload, str):
            res = api_client.post(
                public_ip_url(),
                data=payload,
                headers={"Content-Type": "application/json"},
            )
        else:
            res = api_client.post(
                public_ip_url(),
                json=payload,
            )

        body = parse_json_or_fail(res, "422 public ip response is not valid JSON")

        assert res.status_code == 422
        assert body.get("code") == expected_code, body
