import pytest
import time

from data.block_storage_payload import edit_snapshot_payload

class TestSnapshot:

    

    def test_post_snapshot(self, snapshot):
        print("Created Snapshot ID:", snapshot)
        assert snapshot is not None, snapshot.response.text

    def test_get_snapshot(self, api_client):
        storage_endpoint = f"{api_client.BASE_URL}/storage/block_storage/snapshot"
        response = api_client.get(storage_endpoint)

        print("RESPONSE:", response.text)
        assert response.status_code == 200


    def test_patch_snapshot(self, api_client, snapshot):
        payload = edit_snapshot_payload()


        storage_endpoint = f"{api_client.BASE_URL}/storage/block_storage/snapshot/"f"{snapshot}"
        response = api_client.patch(storage_endpoint, json=payload)

        print("RESPONSE:", response.text)
        assert response.status_code == 200
    

    def test_delete_snapshot(self, api_client, snapshot):
        storage_endpoint = f"{api_client.BASE_URL}/storage/block_storage/snapshot/{snapshot}"
        response = api_client.delete(storage_endpoint)

        print("RESPONSE:", response.text)
        assert response.status_code == 200
    




    
        