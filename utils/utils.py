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

def wait_until_block_storage_available(api_client, block_storage, timeout=30):# 생성한 블록 스토리지 준비 완료 대기
    for _ in range(timeout):
        r = api_client.get(
            f"{api_client.base_url}/storage/block_storage/{block_storage}"
        )
            
        status = r.json().get("status")
        if status == "prepared":
            return
            
        time.sleep(1)

    raise TimeoutError("Block storage not available")

def wait_until_snapshot_deleted(api_client, snapshot_id, timeout=30):
    for _ in range(timeout): # 삭제한 스냅샷 삭제 완료 대기
        r = api_client.get(
            f"{api_client.base_url}/storage/block_storage/snapshot/{snapshot_id}"
        )
            
        status = r.json().get("status")
        if status == "deleted":
            return
            
        time.sleep(1)

    raise TimeoutError("Snapshot not deleted")