# tests/test_network_error_response.py

import os
import pytest
from dotenv import load_dotenv

from data.network_error_payloads import (
    INVALID_FIREWALL_RULE_CASES,
    INVALID_PUBLIC_IP_CASES,
    detach_public_ip_payload,
)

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


# ======================================================
# 409 Conflict
# ======================================================

class TestNetwork409:
    def test_patch_deleted_public_ip(self, api_client):
        # ER-409-09
        deleted_ip_id = os.getenv("DELETED_PUBLIC_IP_ID")
        assert deleted_ip_id

        res = api_client.patch(
            public_ip_url(deleted_ip_id),
            json=detach_public_ip_payload(),
        )

        body = parse_json_or_fail(res, "409 deleted public ip")
        assert res.status_code == 409
        assert body.get("code") == "unexpected_status"

    def test_delete_deleted_public_ip(self, api_client):
        # ER-409-10
        deleted_ip_id = os.getenv("DELETED_PUBLIC_IP_ID")
        assert deleted_ip_id

        res = api_client.delete(public_ip_url(deleted_ip_id))
        body = parse_json_or_fail(res, "409 deleted public ip")

        assert res.status_code == 409
        assert body.get("code") == "unexpected_status"

    def test_delete_attached_public_ip(self, api_client):
        # ER-409-11 (NIC attached)
        attached_ip_id = os.getenv("ATTACHED_PUBLIC_IP_ID")
        assert attached_ip_id

        res = api_client.delete(public_ip_url(attached_ip_id))
        body = parse_json_or_fail(res, "409 attached public ip")

        # 실제 서버 동작 기준
        assert res.status_code == 409
        assert body.get("code") == "unexpected_status"


# ======================================================
# 422 Unprocessable Entity
# ======================================================

class TestNetwork422:
    @pytest.mark.parametrize(
        "payload, expected_code",
        INVALID_FIREWALL_RULE_CASES,
    )
    def test_patch_virtual_network_invalid_firewall(
        self, api_client, payload, expected_code
    ):
        # ER-422-09, ER-422-10
        res = api_client.patch(
            virtual_network_url(),
            json=payload,
        )

        body = parse_json_or_fail(res, "422 firewall invalid payload")
        assert res.status_code == 422
        assert body.get("code") == expected_code

    @pytest.mark.parametrize(
        "payload, expected_code",
        INVALID_PUBLIC_IP_CASES,
    )
    def test_post_public_ip_invalid_payload(
        self, api_client, payload, expected_code
    ):
        # ER-422-11, ER-422-12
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

        body = parse_json_or_fail(res, "422 public ip invalid payload")
        assert res.status_code == 422
        assert body.get("code") == expected_code
