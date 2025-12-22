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
assert TOKEN, "API_TOKEN 누락 (.env 확인)"


# 공통 Header Fixture
@pytest.fixture(scope="session")
def auth_headers():
    return {
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json",
        "Accept": "*/*",
    }


# 공용 상태 저장소 (session)
@pytest.fixture(scope="session")
def session_state():
    """
    테스트 간 공유가 필요한 값 저장용
    - PUBLIC_IP_ID 를 여기 저장
    """
    return {}


# 네트워크 > 가상 네트워크 - 방화벽 규칙
def test_net_fr_01_add_firewall_rule(auth_headers):
    """NET-FR-01 방화벽 규칙 추가"""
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


def test_net_fr_02_modify_firewall_rule(auth_headers):
    """NET-FR-02 방화벽 규칙 수정"""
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


def test_net_fr_03_delete_firewall_rules(auth_headers):
    """NET-FR-03 방화벽 규칙 삭제"""
    url = f"{BASE_URL}/api/user/resource/network/virtual_network/{VNET_ID}"

    payload = {"firewall_rules": []}

    res = requests.patch(url, json=payload, headers=auth_headers)
    assert res.status_code == 200, res.text
    assert res.json().get("id"), res.text


def test_net_fr_04_reorder_firewall_rules(auth_headers):
    """NET-FR-04 방화벽 규칙 순서 변경"""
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


# 네트워크 > 공인 IP
def test_net_ip_01_create_public_ip(auth_headers, session_state):
    """NET-IP-01 공인 IP 생성"""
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

    # 다음 테스트들이 쓰도록 저장
    session_state["PUBLIC_IP_ID"] = public_ip_id


def test_net_ip_02_modify_public_ip(auth_headers, session_state):
    """NET-IP-02 공인 IP 수정 (연결 해제 예시)"""
    public_ip_id = session_state.get("PUBLIC_IP_ID")
    assert public_ip_id, "NET-IP-01에서 PUBLIC_IP_ID 생성 실패 또는 세션 저장 실패"

    url = f"{BASE_URL}/api/user/resource/network/public_ip/{public_ip_id}"

    payload = {"attached_network_interface_id": None}

    res = requests.patch(url, json=payload, headers=auth_headers)
    assert res.status_code == 200, res.text
    assert res.json().get("id") == public_ip_id, res.text


def test_net_ip_03_delete_public_ip(auth_headers, session_state):
    """NET-IP-03 공인 IP 삭제"""
    public_ip_id = session_state.get("PUBLIC_IP_ID")
    assert public_ip_id, "NET-IP-01에서 PUBLIC_IP_ID 생성 실패 또는 세션 저장 실패"

    url = f"{BASE_URL}/api/user/resource/network/public_ip/{public_ip_id}"

    res = requests.delete(url, headers=auth_headers)

    # 200으로 성공
    assert res.status_code == 200, res.text
