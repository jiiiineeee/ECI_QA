from datetime import datetime


# ---------- Firewall rule payloads ----------

def allow_all_rule():
    return {
        "source": "0.0.0.0/0",
        "destination": "0.0.0.0/0",
        "port": None,
        "port_end": None,
        "action": "ACCEPT",
        "comment": "",
    }


# ---------- Public IP payloads ----------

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

def network_nic_payload():
    return {
        "name": f"team1-test-data",
        "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "dr":"false",
        "network_gw":"192.168.0.1/24",
        "network_cidr":"192.168.0.0/16"
    }


"""
네트워크 API 에러 테스트용 payload 모음
"""

# ======================================================
# Public IP
# ======================================================

def invalid_json_payload():
    # JSON 파싱 에러 유도
    return "{ invalid json }"


# ---------- 422 INVALID CASES (Public IP) ----------

INVALID_PUBLIC_IP_CASES = [
    (
        # zone_id 누락 (ER-422-11)
        {
            "dr": False,
            "ddos": True,
            "tags": {},
        },
        "invalid_parameters",
    ),
    (
        # JSON 구조 오류 (ER-422-12)
        invalid_json_payload(),
        "invalid_parameters",
    ),
]


# ======================================================
# Firewall Rule
# ======================================================

# ---------- 422 INVALID CASES (Firewall) ----------

INVALID_FIREWALL_RULE_CASES = [
    (
        # proto 누락 (ER-422-09, ER-422-10)
        {
            "firewall_rules": [
                {
                    "source": "0.0.0.0/0",
                    "destination": "0.0.0.0/0",
                    "port": None,
                    "port_end": None,
                    "action": "ACCEPT",
                    "comment": "",
                }
            ]
        },
        "invalid_parameters",
    ),
    (
        # firewall_rules 타입 오류
        {
            "firewall_rules": {
                "proto": "TCP",
            }
        },
        "invalid_parameters",
    ),
    (
        # firewall_rules 내부 empty
        {
            "firewall_rules": [{}],
        },
        "invalid_parameters",
    ),
]
