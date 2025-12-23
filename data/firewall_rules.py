# data/firewall_rules.py
from __future__ import annotations


def firewall_rule(
    proto: str,
    source: str = "0.0.0.0/0",
    destination: str = "0.0.0.0/0",
    port=None,
    port_end=None,
    action: str = "ACCEPT",
    comment: str = "",
) -> dict:
    """
    방화벽 규칙 1개 dict 생성기.
    - dict 공유/오염 방지: 매번 새 dict 반환
    """
    return {
        "proto": proto,
        "source": source,
        "destination": destination,
        "port": port,
        "port_end": port_end,
        "action": action,
        "comment": comment,
    }


def allow_all_tcp(**overrides) -> dict:
    base = firewall_rule("TCP")
    base.update(overrides)
    return base


def allow_all_udp(**overrides) -> dict:
    base = firewall_rule("UDP")
    base.update(overrides)
    return base
