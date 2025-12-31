# 방화벽 PATCH는 서버 기준상 invalid payload여도 200
INVALID_FIREWALL_RULE_CASES = [
    ({}, None),
    ({"rules": "invalid"}, None),
]

INVALID_PUBLIC_IP_CASES = [
    ({}, "invalid_parameters"),
    (
        {
            "zone_id": 123,
            "dr": False,
            "ddos": True,
            "tags": {},
        },
        "invalid_parameters",
    ),
    ("{ invalid json }", "invalid_parameters"),
]


def detach_public_ip_payload():
    return {
        "attached_network_interface_id": None,
    }
