import os
import pytest
from dotenv import load_dotenv

from config.config import Config
from data.network_payloads import (
    create_public_ip_payload,
    detach_public_ip_payload,
)

load_dotenv()

ZONE_ID = os.getenv("ZONE_ID")
assert ZONE_ID, "ZONE_ID 누락 (.env 확인)"

BASE_API_URL = f"{Config.test_url1}/network/public_ip"


def public_ip_url(public_ip_id=None):
    return f"{BASE_API_URL}/{public_ip_id}" if public_ip_id else BASE_API_URL


# ======================================================
# helpers
# ======================================================

def parse_json_or_fail(res, message):
    try:
        return res.json()
    except ValueError:
        pytest.fail(
            f"{message} | status={res.status_code}, body={res.text}"
        )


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
        assert "id" in body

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
