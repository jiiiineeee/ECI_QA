import pytest
from config.config import Config


# ======================================================
# Network Base Helpers
# ======================================================

def virtual_network_url() -> str:
    """
    Virtual Network detail endpoint
    """
    return f"{Config.API_URL}/network/virtual_network/{Config.VNET_ID}"


def parse_json_or_fail(res, message: str):
    """
    JSON 응답 파싱 실패 시 즉시 테스트 실패
    """
    try:
        return res.json()
    except ValueError:
        pytest.fail(
            f"{message} | status={res.status_code}, body={res.text}"
        )


def patch_firewall_rules(api_client, rules: list):
    """
    방화벽 규칙 PATCH
    - 상태 변경만 담당
    - firewall_rules는 응답에 없을 수 있음
    """
    res = api_client.patch(
        virtual_network_url(),
        json={"firewall_rules": rules},
    )
    body = res.json() if res.content else {}
    return res, body


def get_firewall_rules(api_client):
    """
    방화벽 규칙 조회는 항상 GET으로 수행
    """
    res = api_client.get(virtual_network_url())
    body = parse_json_or_fail(res, "Firewall rule GET failed")
    return res, body.get("firewall_rules", [])
