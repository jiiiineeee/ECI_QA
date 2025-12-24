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
        pytest.fail(f"{message} | status={res.status_code}, body={res.text}")


def print_response(res, title=None):
    prefix = f"[{title}]" if title else "[RESPONSE]"
    print(f"\n{prefix}")
    print(f"STATUS : {res.status_code}")
    print(f"URL    : {res.request.method} {res.request.url}")
    try:
        print("BODY   :", res.json())
    except ValueError:
        print("BODY   :", res.text)


# ---------- 401 Unauthorized (인증 정책) ----------

class TestNetwork401:
    def test_patch_virtual_network_not_bearer(self):
        # Authorization 헤더는 있으나 Bearer 스킴이 아님
        res = requests.patch(
            virtual_network_url(),
            headers={"Authorization": "Basic abc"},
            json={"firewall_rules": []},
        )
        body = parse_json_or_fail(res, "401 response is not valid JSON")
        print_response(res, "401 not bearer")

        assert res.status_code == 401
        assert body.get("detail") == "Not authenticated"


# ---------- 403 Forbidden (세션/토큰 정책) ----------

class TestNetwork403:
    def test_patch_virtual_network_expired_token(self):
        # 만료되었거나 유효하지 않은 Bearer 토큰
        token = os.getenv("EXPIRED_API_TOKEN")
        assert token, "EXPIRED_API_TOKEN 필요"

        res = requests.patch(
            virtual_network_url(),
            headers={"Authorization": f"Bearer {token}"},
            json={"firewall_rules": []},
        )
        body = parse_json_or_fail(res, "403 response is not valid JSON")
        print_response(res, "403 expired token")

        assert res.status_code == 403
        assert body.get("code") in {
            "expired_token",
            "no_matched_session",
            "wrong_token_format",
        }


# ---------- 404 Not Found (라우팅 정책) ----------

class TestNetwork404:
    def test_patch_virtual_network_wrong_path(self, api_client):
        # 존재하지 않는 API 경로
        res = api_client.get(f"{BASE_API_URL}/network/virtual_net/{VNET_ID}")
        print_response(res, "404 wrong virtual network path")

        assert res.status_code == 404

    def test_get_public_ip_wrong_path(self, api_client):
        # 존재하지 않는 API 경로
        res = api_client.get(f"{BASE_API_URL}/network/public-ip")
        print_response(res, "404 wrong public ip path")

        assert res.status_code == 404


# ---------- 409 Conflict (리소스 상태 정책) ----------

class TestNetwork409:
    def test_delete_public_ip_attached(self, api_client):
        # 다른 리소스에 연결된 상태라 삭제 불가
        attached_ip_id = os.getenv("ATTACHED_PUBLIC_IP_ID")
        assert attached_ip_id, "ATTACHED_PUBLIC_IP_ID 필요"

        res = api_client.delete(public_ip_url(attached_ip_id))
        body = parse_json_or_fail(res, "409 response is not valid JSON")
        print_response(res, "409 attached public ip")

        assert res.status_code == 409


# ---------- 422 Unprocessable Entity (요청 검증 정책) ----------

class TestNetwork422:
    @pytest.mark.parametrize(
        "payload, expected_code",
        INVALID_FIREWALL_RULE_CASES,
    )
    def test_patch_virtual_network_invalid_payload(
        self, api_client, payload, expected_code
    ):
        # 방화벽 규칙 요청 바디 유효성 실패
        res = api_client.patch(
            virtual_network_url(),
            json=payload,
        )
        body = parse_json_or_fail(res, "422 firewall response is not valid JSON")
        print_response(res, "422 invalid firewall payload")

        assert res.status_code == 422
        assert body.get("code") == expected_code

    @pytest.mark.parametrize(
        "payload, expected_code",
        INVALID_PUBLIC_IP_CASES,
    )
    def test_post_public_ip_invalid_payload(
        self, api_client, payload, expected_code
    ):
        # 공인 IP 생성 요청 바디 유효성 실패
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
        print_response(res, "422 invalid public ip payload")

        assert res.status_code == 422
        assert body.get("code") == expected_code
