# data/firewall_rules.py
"""
방화벽 규칙 정상/비정상 payload factory
"""

def allow_all_tcp():
    return {
        "proto": "TCP",
        "source": "0.0.0.0/0",
        "destination": "0.0.0.0/0",
        "port": None,
        "port_end": None,
        "action": "ACCEPT",
        "comment": ""
    }


def allow_all_udp():
    return {
        "proto": "UDP",
        "source": "0.0.0.0/0",
        "destination": "0.0.0.0/0",
        "port": None,
        "port_end": None,
        "action": "ACCEPT",
        "comment": ""
    }


# ---------- 422 INVALID CASES ----------

INVALID_FIREWALL_RULE_CASES = [
    (
        # proto 누락
        {
            "firewall_rules": [
                {
                    "source": "0.0.0.0/0",
                    "destination": "0.0.0.0/0",
                    "port": None,
                    "port_end": None,
                    "action": "ACCEPT",
                    "comment": ""
                }
            ]
        },
        "invalid_parameters"
    ),
    (
        # firewall_rules 타입 오류
        {
            "firewall_rules": {
                "proto": "TCP"
            }
        },
        "invalid_parameters"
    ),
    (
        # firewall_rules 내부 empty
        {
            "firewall_rules": [{}]
        },
        "invalid_parameters"
    ),
]
