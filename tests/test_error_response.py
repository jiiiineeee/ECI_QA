import os
import pytest
import requests
from dotenv import load_dotenv
from config.config import Config
from utils.logger import Log


load_dotenv()

BASE_URL = os.getenv("BASE_URL")
VNET_ID = os.getenv("VNET_ID")
API_TOKEN = os.getenv("API_TOKEN")
EXPIRED_API_TOKEN = os.getenv("EXPIRED_API_TOKEN")

assert BASE_URL, "BASE_URL 누락 (.env 확인)"
assert VNET_ID, "VNET_ID 누락 (.env 확인)"


# ======================================================
# helpers
# ======================================================

def protected_url():
    # ✅ 인증/권한/에러 규약이 안정적인 리소스 API
    return f"{Config.API_URL}/network/virtual_network/{VNET_ID}"


def parse_json_or_text(res):
    try:
        return res.json()
    except ValueError:
        return res.text


# ======================================================
# 401 Unauthorized
# ======================================================

class TestAuthError401:
    def test_401_without_authorization_header(self):
        # ER-401-01
        res = requests.patch(
            protected_url(),
            json={"firewall_rules": []},
        )

        body = parse_json_or_text(res)
        assert res.status_code == 401
        assert body == {"detail": "Not authenticated"}

    def test_401_not_bearer_scheme(self):
        # ER-401-02
        res = requests.patch(
            protected_url(),
            headers={"Authorization": "Basic abc"},
            json={"firewall_rules": []},
        )

        body = parse_json_or_text(res)
        assert res.status_code == 401
        assert body == {"detail": "Not authenticated"}


# ======================================================
# 403 Forbidden
# ======================================================

class TestAuthError403:
    def test_expired_token(self):
        # ER-403-01
        if not EXPIRED_API_TOKEN:
            pytest.skip("EXPIRED_API_TOKEN 미설정")

        res = requests.patch(
            protected_url(),
            headers={"Authorization": f"Bearer {EXPIRED_API_TOKEN}"},
            json={"firewall_rules": []},
        )

        body = parse_json_or_text(res)

        assert res.status_code == 403
        assert body.get("code") == "expired_token"

    def test_invalid_or_no_matched_session(self):
        # ER-403-02
        res = requests.patch(
            protected_url(),
            headers={"Authorization": "Bearer invalid.session.token"},
            json={"firewall_rules": []},
        )

        body = parse_json_or_text(res)

        assert res.status_code == 403
        assert body.get("code") in {
            "no_matched_session",
            "wrong_token_format",
        }

    def test_wrong_token_format(self):
        # ER-403-03
        res = requests.patch(
            protected_url(),
            headers={"Authorization": "Bearer 12345"},
            json={"firewall_rules": []},
        )

        body = parse_json_or_text(res)

        assert res.status_code == 403
        assert body.get("code") == "wrong_token_format"


# ======================================================
# 404 Not Found
# ======================================================

class TestRoutingError404:
    def test_404_wrong_path(self):
        # ER-404-01
        res = requests.get(
            f"{Config.API_URL}/network/virtual_net/{VNET_ID}"
        )

        body = parse_json_or_text(res)
        assert res.status_code == 404
        assert body == {"detail": "Not Found"}
