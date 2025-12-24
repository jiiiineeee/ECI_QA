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


# helpers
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


# 401 Unauthorized (인증 정책)
class TestNetwork401:
    def test_patch_virtual_network_not_bearer(self):
        res = requests.patch(
            virtual_network_url(),
            headers={"Authorization": "Basic abc"},
            json={"firewall_rules": []},
        )

        body = parse_json_or_fail(res, "401 response is not valid JSON")

        assert res.status_code == 401
        assert body.get("detail") == "Not authenticated", body


# 403 Forbidden (세션/토큰 정책)
class TestNetwork403:
    def test_patch_virtual_network_expired_token(self):
        token = os.getenv("EXPIRED_API_TOKEN")
        assert token, "EXPIRED_API_TOKEN 필요"

        res = requests.patch(
            virtual_network_url(),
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


# 404 Not Found (라우팅 정책)
class TestNetwork404:
    def test_patch_virtual_network_wrong_path(self, api_client):
        url = f"{BASE_API_URL}/network/virtual_net/{VNET_ID}"

        res = api_client.get(url)

        assert res.status_code == 404

    def test_get_public_ip_wrong_path(self, api_client):
        url = f"{BASE_API_URL}/network/public-ip"

        res = api_client.get(url)

        assert res.status_code == 404


# 409 Conflict (리소스 상태 정책)
class TestNetwork409:
    def test_delete_public_ip_attached(self, api_client):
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


# 422 Unprocessable Entity (요청 검증 정책)
class TestNetwork422:
    @pytest.mark.parametrize(
        "payload, expected_code",
        INVALID_FIREWALL_RULE_CASES,
    )
    def test_patch_virtual_network_invalid_payload(
        self, api_client, payload, expected_code
    ):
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
    def test_post_public_ip_invalid_payload(
        self, api_client, payload, expected_code
    ):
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
