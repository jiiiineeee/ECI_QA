from datetime import datetime

# data/network_payloads.py

# ---------- Firewall rule payloads ----------

def allow_all_tcp():
    return {
        "proto": "TCP",
        "source": "0.0.0.0/0",
        "destination": "0.0.0.0/0",
        "port": None,
        "port_end": None,
        "action": "ACCEPT",
        "comment": "",
    }


def allow_all_udp():
    return {
        "proto": "UDP",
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
        "name": f"team1-test-{datetime.now().strftime('%y%m%d__%H:%M:%S')}",
        "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "dr":"false",
        "network_gw":"192.168.0.1/24",
        "network_cidr":"192.168.0.0/16"
    }
