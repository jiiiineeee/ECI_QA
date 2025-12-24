#일단 유틸에다 뒀는데 다른곳에 두는게 나을거 같으면 옮기겠습니다
import pytest


@pytest.fixture
def block_storage(api_client): #블록 스토리지 생성 후 id 반환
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
      
    api_client.delete( # 종료할 때 생성한 블록 스토리지 delete
        f"{api_client.base_url}/storage/block_storage/{storage_id}"
    )
       
@pytest.fixture 
def block_storage_for_delete(api_client): #삭제된거 다시 delete 리퀘스트 보내면 문제 있을수도 있어서 삭제 전용으로 생성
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
