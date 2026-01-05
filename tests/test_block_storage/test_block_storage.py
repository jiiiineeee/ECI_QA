import pytest
from data.block_storage_payload import edit_block_storage_payload


class TestBlockStorage:
    
    def test_post_block_storage(self, block_storage):
        print("Created Block Storage ID:", block_storage)
        assert block_storage is not None, block_storage.response.text

        
    def test_get_block_storage(self, api_client):
        storage_endpoint = f"{api_client.BASE_URL}/storage/block_storage"
        response = api_client.get(storage_endpoint)
        
        print("RESPONSE:", response.text)
        assert response.status_code == 200

    
    def test_patch_block_storage(self, api_client, block_storage):
        
        payload = edit_block_storage_payload()

        storage_endpoint = f"{api_client.BASE_URL}/storage/block_storage/"f"{block_storage}"
        response = api_client.patch(storage_endpoint, json=payload)

        print("RESPONSE:", response.text)
        assert response.status_code == 200
        
    def test_delete_block_storage(self, api_client, block_storage_for_delete):
        storage_endpoint = f"{api_client.BASE_URL}/storage/block_storage/"f"{block_storage_for_delete}"
        response = api_client.delete(storage_endpoint)

        print("RESPONSE:", response.text)
        assert response.status_code == 200
        
