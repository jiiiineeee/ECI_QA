# data/public_ip_payloads.py
"""
공인 IP payload factory
"""

def create_public_ip_payload(zone_id: str):
    return {
        "zone_id": zone_id,
        "dr": False,
        "ddos": True,
        "tags": {}
    }


def detach_public_ip_payload():
    return {
        "attached_network_interface_id": None
    }


# ---------- 422 INVALID CASES ----------

INVALID_PUBLIC_IP_CASES = [
    (
        # zone_id 누락
        {
            "dr": False,
            "ddos": True,
            "tags": {}
        },
        "invalid_parameters"
    ),
    (
        # JSON 구조 오류
        "{ invalid json }",
        "invalid_parameters"
    ),
]
