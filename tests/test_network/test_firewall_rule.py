import pytest
from config.config import Config
from utils.logger import Log


BASE_URL = f"{Config.API_URL}/network/public_ip"


def public_ip_url(public_ip_id=None):
    return f"{BASE_URL}/{public_ip_id}" if public_ip_id else BASE_URL


# =========================
# NET-IP-01 POST 생성
# =========================
def test_public_ip_post_create(api_client, session_state):
    payload = {
        "zone_id": Config.ZONE_ID,
        "dr": False,
        "ddos": True,
        "tags": {}
    }

    res = api_client.post(public_ip_url(), json=payload)
    assert res.status_code == 200

    body = res.json()
    assert "id" in body

    session_state["public_ip_id"] = body["id"]


# =========================
# NET-IP-02 GET 조회
# =========================
def test_public_ip_get_list(api_client):
    res = api_client.get(public_ip_url())
    assert res.status_code == 200

    body = res.json()
    assert isinstance(body, list)

    for item in body:
        assert "id" in item
        assert "ip" in item
        assert item["status"] == "active"


# =========================
# NET-IP-03 PATCH 수정
# (연결 해제: attached_network_interface_id = null)
# =========================
def test_public_ip_patch_detach(api_client, session_state):
    public_ip_id = session_state.get("public_ip_id")
    assert public_ip_id

    payload = {
        "attached_network_interface_id": None
    }

    res = api_client.patch(
        public_ip_url(public_ip_id),
        json=payload
    )
    assert res.status_code == 200

    body = res.json()
    assert body["id"] == public_ip_id


# =========================
# NET-IP-04 DELETE 삭제
# (NIC 미연결 상태여야 함)
# =========================
def test_public_ip_delete(api_client, session_state):
    public_ip_id = session_state.get("public_ip_id")
    assert public_ip_id

    res = api_client.delete(public_ip_url(public_ip_id))
    assert res.status_code == 200
