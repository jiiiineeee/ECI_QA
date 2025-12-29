# data/network_error_payloads.py

"""
네트워크 API 에러 테스트용 payload 모음
"""

# ======================================================
# Public IP
# ======================================================

def create_public_ip_payload(zone_id: str):
    return {
        "zone_id": zone_id,
        "dr": False,
        "ddos": True,
        "tags": {},
    }


def detach_public_ip_payload():
    return {
        "attached_network_interface_id": None,
    }


def invalid_json_payload():
    # JSON 파싱 에러 유도
    return "{ invalid json }"