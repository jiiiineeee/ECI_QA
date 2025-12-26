import os
import pytest
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
VNET_ID = os.getenv("VNET_ID")

assert BASE_URL
assert VNET_ID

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


def print_response(res, title=None):
    prefix = f"[{title}]" if title else "[RESPONSE]"
    print(f"\n{prefix}")
    print(f"STATUS : {res.status_code}")
    print(f"URL    : {res.request.method} {res.request.url}")
    try:
        print("BODY   :", res.json())
    except ValueError:
        print("BODY   :", res.text)


# ======================================================
# 401 Unauthorized
# ======================================================

class TestNetwork401:
    def test_patch_virtual_network_not_authenticated(self):
        # ER-401-01
        # Authorization 헤더는 있으나 Bearer 스킴이 아님
        res = requests.patch(
            virtual_network_url(),
            headers={"Authorization": "Basic abc"},
            json={"firewall_rules": []},
        )
        body = parse_json_or_fail(res, "401 response is not valid JSON")
        print_response(res, "ER-401-01")

        assert res.status_code == 401
        assert body == {"detail": "Not authenticated"}


# ======================================================
# 403 Forbidden
# ======================================================

class TestNetwork403:
    def test_patch_virtual_network_expired_token(self):
        # ER-403-01
        token = os.getenv("EXPIRED_API_TOKEN")
        assert token, "EXPIRED_API_TOKEN 필요"

        res = requests.patch(
            virtual_network_url(),
            headers={"Authorization": f"Bearer {token}"},
            json={"firewall_rules": []},
        )
        body = parse_json_or_fail(res, "403 expired_token response invalid")
        print_response(res, "ER-403-01")

        assert res.status_code == 403
        assert body.get("code") == "expired_token"
            
    def test_patch_virtual_network_no_matched_session(self):
        # ER-403-02
        res = requests.patch(
            virtual_network_url(),
            headers={"Authorization": "Bearer invalid.session.token"},
            json={"firewall_rules": []},
        )
        body = parse_json_or_fail(res, "403 no_matched_session response invalid")
        print_response(res, "ER-403-02")

        assert res.status_code == 403
        assert body.get("code") in {
            "no_matched_session",
            "wrong_token_format",
        }

    def test_patch_virtual_network_wrong_token_format(self):
        # ER-403-03
        res = requests.patch(
            virtual_network_url(),
            headers={"Authorization": "Bearer 12345"},
            json={"firewall_rules": []},
        )
        body = parse_json_or_fail(res, "403 wrong_token_format response invalid")
        print_response(res, "ER-403-03")

        assert res.status_code == 403
        assert body.get("code") == "wrong_token_format"


# ======================================================
# 404 Not Found
# ======================================================

class TestNetwork404:
    def test_patch_virtual_network_wrong_path(self, api_client):
        # ER-404-01
        res = api_client.get(
            f"{BASE_API_URL}/network/virtual_net/{VNET_ID}"
        )
        body = parse_json_or_fail(res, "404 response is not valid JSON")
        print_response(res, "ER-404-01")

        assert res.status_code == 404
        assert body == {"detail": "Not Found"}

    def test_get_public_ip_wrong_path(self, api_client):
        # ER-404-01 (공인 IP 잘못된 경로)
        res = api_client.get(
            f"{BASE_API_URL}/network/public-ip"
        )
        body = parse_json_or_fail(res, "404 response is not valid JSON")
        print_response(res, "ER-404-01 public-ip")

        assert res.status_code == 404
        assert body == {"detail": "Not Found"}
