from datetime import datetime


class CommonNetworkPayload:
    payload = {
        "name": f"team1-test-{datetime.now().strftime('%y%m%d__%H:%M:%S')}",
        "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "dr":"false",
        "network_gw":"192.168.0.1/24",
        "network_cidr":"192.168.0.0/16"
    }