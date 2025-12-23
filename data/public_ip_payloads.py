# data/public_ip_payloads.py
from __future__ import annotations


def create_public_ip_payload(
    zone_id: str,
    dr: bool = False,
    ddos: bool = True,
    tags: dict | None = None,
) -> dict:
    """
    Public IP 생성 payload 생성기.
    - 매번 새 dict 반환 (공유/오염 방지)
    """
    return {
        "zone_id": zone_id,
        "dr": dr,
        "ddos": ddos,
        "tags": tags or {},
    }


def detach_public_ip_payload() -> dict:
    """Public IP NIC 연결 해제 payload"""
    return {"attached_network_interface_id": None}
