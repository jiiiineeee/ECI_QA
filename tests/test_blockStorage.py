import pytest
from tests.conftest import block_storage, block_storage_for_delete

class TestBlockStorage:
    
    def test_post_block_storage(self, block_storage):
        print("Created Block Storage ID:", block_storage)
        assert block_storage is not None, block_storage.response.text

        
    def test_get_block_storage(self, api_client):
        storage_endpoint = f"{api_client.base_url}/storage/block_storage"
        response = api_client.get(storage_endpoint)
        
        print("RESPONSE:", response.text)
        assert response.status_code == 200

    
    def test_patch_block_storage(self, api_client, block_storage):
        
        payload = {
            "name": "disk-t1-1",
        }

        storage_endpoint = f"{api_client.base_url}/storage/block_storage/"f"{block_storage}"
        response = api_client.patch(storage_endpoint, json=payload)

        print("RESPONSE:", response.text)
        assert response.status_code == 200
        
    def test_delete_block_storage(self, api_client, block_storage_for_delete):
        storage_endpoint = f"{api_client.base_url}/storage/block_storage/"f"{block_storage_for_delete}"
        response = api_client.delete(storage_endpoint)

        print("RESPONSE:", response.text)
        assert response.status_code == 200
        

    def test_bs_error_409(self, api_client, block_storage_for_delete):# 이미 삭제된 블록 스토리지 삭제 시도
        storage_endpoint = f"{api_client.base_url}/storage/block_storage/"f"{block_storage_for_delete}"
        
        response = api_client.delete(storage_endpoint) # 첫번째 삭제 시도
        print("STATUS_CODE:", response.status_code)
        assert response.status_code == 200

        response = api_client.delete(storage_endpoint) # 두번째 삭제 시도
        print("STATUS_CODE:", response.status_code)
        print("RESPONSE:", response.text)
        assert response.status_code == 409
    
    def test_bs_error_422(self, api_client): #존재하지 않는 존에 블록 스토리지 생성 시도
        payload = {
            "name": "disk-t1",
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad",
            "size_gib": 10,
            "dr": False,
            "image_id": None,
            "snapshot_id": None
        }

        storage_endpoint = f"{api_client.base_url}/storage/block_storage"
        response = api_client.post(storage_endpoint, json=payload)

        print("STATUS_CODE::", response.status_code)
        print("RESPONSE:", response.text)
        assert response.status_code == 422
    