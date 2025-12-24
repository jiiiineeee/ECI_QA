
import pytest


@pytest.fixture
def block_storage(api_client):
    payload = {
        "name": "disk-t1",
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "size_gib": 10,
        "dr": False,
        "image_id": None,
        "snapshot_id": None
    }
    response = api_client.post(f"{api_client.base_url}/storage/block_storage",
    json=payload)        
    response.raise_for_status()
    storage_id = response.json()["id"]

    print("Created Block Storage ID:", storage_id)

    yield storage_id
      
    api_client.delete( # 테스트 종료후 삭제, 생성이나 수정 성공여부 직접 접속해서 확인할때는 주석처리
        f"{api_client.base_url}/storage/block_storage/{storage_id}"
    )
       
@pytest.fixture
def block_storage_for_delete(api_client):
    payload = {
        "name": "disk-t1",
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "size_gib": 10,
        "dr": False,            
        "image_id": None,
        "snapshot_id": None
    }        
    response = api_client.post(f"{api_client.base_url}/storage/block_storage",
    json=payload)
    response.raise_for_status()
    storage_id = response.json()["id"]

    yield storage_id
