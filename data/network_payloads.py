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
