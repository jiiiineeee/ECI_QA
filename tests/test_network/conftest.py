# tests/test_network/conftest.py

import pytest
import random

from api.network_api import NetworkAPI

# ROOT conftest의 fixture를 그대로 재사용
from tests.conftest import auth_token, api_client


# -----------------------------
# Network API Wrapper
# -----------------------------
@pytest.fixture
def network_api(api_client):
    return NetworkAPI(api_client)


# -----------------------------
# 상태 공유용
# -----------------------------
@pytest.fixture(scope="session")
def session_state():
    """네트워크 테스트 간 상태 공유"""
    return {}


# -----------------------------
# Virtual Network
# -----------------------------
@pytest.fixture
def create_vn_uuid(network_api):
    endpoint = "virtual_network"
    rand = random.randint(1000, 9999)

    payload = {
        "name": f"team1-vn-{rand}",
        "network_cidr": "192.168.0.0/16"
    }

    res = network_api.post_network_api(endpoint, **payload)
    assert res.status_code in (200, 201), f"VN 생성 실패: {res.text}"

    vn_id = res.json()["id"]
    yield vn_id

    network_api.delete_network_api(endpoint, vn_id)


# -----------------------------
# Subnet
# -----------------------------
@pytest.fixture
def create_subnet_uuid(network_api, create_vn_uuid):
    endpoint = "subnet"
    rand = random.randint(10, 250)

    payload = {
        "name": f"team1-sub-{rand}",
        "attached_network_id": create_vn_uuid,
        "network_cidr": "192.168.1.0/24",
        "network_gw": "192.168.1.1"
    }

    res = network_api.post_network_api(endpoint, **payload)
    assert res.status_code in (200, 201), f"Subnet 생성 실패: {res.text}"

    subnet_id = res.json()["id"]
    yield subnet_id

    network_api.delete_network_api(endpoint, subnet_id)


# -----------------------------
# Network Interface
# -----------------------------
@pytest.fixture
def create_nic_uuid(network_api, create_subnet_uuid):
    endpoint = "network_interface"
    rand = random.randint(1000, 9999)

    payload = {
        "name": f"team1-nic-{rand}",
        "attached_subnet_id": create_subnet_uuid
    }

    res = network_api.post_network_api(endpoint, **payload)
    assert res.status_code in (200, 201), f"NIC 생성 실패: {res.text}"

    nic_id = res.json()["id"]
    yield nic_id

    network_api.delete_network_api(endpoint, nic_id)
