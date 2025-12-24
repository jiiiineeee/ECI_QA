import pytest
from utils.fixtures import block_storage, block_storage_for_delete

class TestBlockStorage:
    
    def test_create_block_storage(self, block_storage):
        assert block_storage is not None, block_storage.response.text

        print("Created Block Storage ID:", block_storage)
    
    def test_get_block_storage(self, api_client):
        storage_endpoint = f"{api_client.base_url}/storage/block_storage"
        response = api_client.get(storage_endpoint)

        assert response.status_code == 200
        print("RESPONSE:", response.text)

    
    def test_patch_block_storage(self, api_client, block_storage):
        
        payload = {
            "name": "disk-t1-1",
        }

        storage_endpoint = f"{api_client.base_url}/storage/block_storage/"f"{block_storage}"
        response = api_client.patch(storage_endpoint, json=payload)

        assert response.status_code == 200
        print("RESPONSE:", response.text)
        
    def test_delete_block_storage(self, api_client, block_storage_for_delete):
        storage_endpoint = f"{api_client.base_url}/storage/block_storage/"f"{block_storage_for_delete}"
        response = api_client.delete(storage_endpoint)

        assert response.status_code == 200
        print("RESPONSE:", response.text)