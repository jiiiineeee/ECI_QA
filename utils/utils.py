import json
from api.network_api import NetworkAPI
import time

def get_any_vn_id(response):
    raw_posts = NetworkAPI.get_network_api("virtual_network", "?skip=0&count=20")
    raw_posts = response.text.strip().split('\n')
    print(f"{raw_posts}")
    if not raw_posts or raw_posts == ['']:
        return None 
    
    for line in raw_posts:
        try:
            data = json.loads(line)
            if isinstance(data, list) and len(data) > 0:
                data = data[0]
            
            if data.get("status") == "active":
                return data.get("id")
                    
        except json.JSONDecodeError:
            continue

    return None

