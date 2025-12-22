import os
import pytest
import requests
from dotenv import load_dotenv

# 환경 변수 로드
load_dotenv()

BASE_URL = os.getenv("BASE_URL")
VNET_ID = os.getenv("VNET_ID")
ZONE_ID = os.getenv("ZONE_ID")
TOKEN = os.getenv("API_TOKEN")

assert BASE_URL, "BASE_URL 누락 (.env 확인)"
assert VNET_ID, "VNET_ID 누락 (.env 확인)"
assert ZONE_ID, "ZONE_ID 누락 (.env 확인)"


# 토큰 로드 로직
def load_api_token():
    token = os.getenv("API_TOKEN")

    if token:
        print("[TOKEN] .env API_TOKEN 사용")
        return token.strip()

    token_file = os.path.join("data", "accessTokenValue.txt")
    assert os.path.exists(token_file), "API_TOKEN, accessTokenValue.txt 없음"

    with open(token_file, "r", encoding="utf-8") as f:
        lines = f.readlines()
        token = lines[-1].strip()

    print("[TOKEN] 파일에서 로드한 토큰 사용")
    return token


# 공통 Header Fixture
@pytest.fixture(scope="session")
def auth_headers():
    token = load_api_token()

    return {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "Accept": "*/*",
    }


# 공용 상태 저장소 (session)
@pytest.fixture(scope="session")
def session_state():
    """
    테스트 간 공유 데이터 저장
    - PUBLIC_IP_ID
    """
    return {}


# 네트워크 > 가상 네트워크 - 방화벽 규칙 추가
def test_net_fr_01_add_firewall_rule(auth_headers):
    url = f"{BASE_URL}/api/user/resource/network/virtual_network/{VNET_ID}"

    payload = {
        "firewall_rules": [
            {
                "proto": "TCP",
                "source": "0.0.0.0/0",
                "destination": "0.0.0.0/0",
                "port": None,
                "port_end": None,
                "action": "ACCEPT",
                "comment": ""
            }
        ]
    }

    res = requests.patch(url, json=payload, headers=auth_headers)
    assert res.status_code == 200, res.text
    assert res.json().get("id"), res.text

# 네트워크 > 가상 네트워크 - 방화벽 규칙 수정
def test_net_fr_02_modify_firewall_rule(auth_headers):
    url = f"{BASE_URL}/api/user/resource/network/virtual_network/{VNET_ID}"

    payload = {
        "firewall_rules": [
            {
                "proto": "UDP",
                "source": "0.0.0.0/0",
                "destination": "0.0.0.0/0",
                "port": None,
                "port_end": None,
                "action": "ACCEPT",
                "comment": ""
            }
        ]
    }

    res = requests.patch(url, json=payload, headers=auth_headers)
    assert res.status_code == 200, res.text
    assert res.json().get("id"), res.text

# 네트워크 > 가상 네트워크 - 방화벽 규칙 삭제
def test_net_fr_03_delete_firewall_rules(auth_headers):
    url = f"{BASE_URL}/api/user/resource/network/virtual_network/{VNET_ID}"

    payload = {"firewall_rules": []}

    res = requests.patch(url, json=payload, headers=auth_headers)
    assert res.status_code == 200, res.text
    assert res.json().get("id"), res.text

# 네트워크 > 가상 네트워크 - 방화벽 규칙 순서 변경
def test_net_fr_04_reorder_firewall_rules(auth_headers):
    url = f"{BASE_URL}/api/user/resource/network/virtual_network/{VNET_ID}"

    payload = {
        "firewall_rules": [
            {
                "proto": "UDP",
                "source": "0.0.0.0/0",
                "destination": "0.0.0.0/0",
                "port": None,
                "port_end": None,
                "action": "ACCEPT",
                "comment": ""
            },
            {
                "proto": "TCP",
                "source": "0.0.0.0/0",
                "destination": "0.0.0.0/0",
                "port": None,
                "port_end": None,
                "action": "ACCEPT",
                "comment": ""
            }
        ]
    }

    res = requests.patch(url, json=payload, headers=auth_headers)
    assert res.status_code == 200, res.text
    assert res.json().get("id"), res.text


# 네트워크 > 공인 IP - 공인 IP 생성
def test_net_ip_01_create_public_ip(auth_headers, session_state):
    url = f"{BASE_URL}/api/user/resource/network/public_ip"

    payload = {
        "zone_id": ZONE_ID,
        "dr": False,
        "ddos": True,
        "tags": {}
    }

    res = requests.post(url, json=payload, headers=auth_headers)
    assert res.status_code == 200, res.text

    public_ip_id = res.json().get("id")
    assert public_ip_id, res.text

    session_state["PUBLIC_IP_ID"] = public_ip_id
    print(f"[PUBLIC_IP_ID] 생성됨: {public_ip_id}")

# 네트워크 > 공인 IP - 공인 IP 수정
def test_net_ip_02_modify_public_ip(auth_headers, session_state):
    public_ip_id = session_state.get("PUBLIC_IP_ID")
    assert public_ip_id, "PUBLIC_IP_ID 없음 (NET-IP-01 실패)"

    url = f"{BASE_URL}/api/user/resource/network/public_ip/{public_ip_id}"

    payload = {"attached_network_interface_id": None}

    res = requests.patch(url, json=payload, headers=auth_headers)
    assert res.status_code == 200, res.text
    assert res.json().get("id") == public_ip_id, res.text

# 네트워크 > 공인 IP - 공인 IP 삭제
def test_net_ip_03_delete_public_ip(auth_headers, session_state):
    public_ip_id = session_state.get("PUBLIC_IP_ID")
    assert public_ip_id, "PUBLIC_IP_ID 없음 (NET-IP-01 실패)"

    url = f"{BASE_URL}/api/user/resource/network/public_ip/{public_ip_id}"

    res = requests.delete(url, headers=auth_headers)
    assert res.status_code == 200, res.text
