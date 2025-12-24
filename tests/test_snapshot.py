import pytest
import time
from utils.fixtures import block_storage

def wait_until_available(api_client, storage_id, timeout=30):
        for _ in range(timeout):
            r = api_client.get(
                f"{api_client.base_url}/storage/block_storage/{storage_id}"
            )
            
            status = r.json().get("status")
            if status == "prepared":
                return
            
            time.sleep(1)

        raise TimeoutError("Block storage not available")

def wait_until_deleted(api_client, snapshot_id, timeout=30):
        for _ in range(timeout):
            r = api_client.get(
                f"{api_client.base_url}/storage/block_storage/snapshot/{snapshot_id}"
            )
            
            status = r.json().get("status")
            if status == "deleted":
                return
            
            time.sleep(1)

        raise TimeoutError("Snapshot not deleted")

class TestSnapshot:

    @pytest.fixture
    def snapshot(self, api_client, block_storage):
        wait_until_available(api_client, block_storage, timeout=30)

        payload = {
            "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "name": "snapshot-t1",
            "block_storage_id": block_storage
        }

        response = api_client.post(f"{api_client.base_url}/storage/block_storage/snapshot", json=payload)
        response.raise_for_status()
        snapshot_id = response.json()["id"]
        

        yield snapshot_id

        api_client.delete(
            f"{api_client.base_url}/storage/block_storage/snapshot/{snapshot_id}"
        )
        wait_until_deleted(api_client, snapshot_id, timeout=30)

    def test_create_snapshot(self, snapshot):
        assert snapshot is not None, snapshot.response.text
        print("Created Snapshot ID:", snapshot)

    def test_get_snapshot(self, api_client):
        storage_endpoint = f"{api_client.base_url}/storage/block_storage/snapshot"
        response = api_client.get(storage_endpoint)

        assert response.status_code == 200
        print("RESPONSE:", response.text)


    def test_patch_snapshot(self, api_client, snapshot):
        payload = {
            "name": "snapshot-t1-1",
        }


        storage_endpoint = f"{api_client.base_url}/storage/block_storage/snapshot/"f"{snapshot}"
        response = api_client.patch(storage_endpoint, json=payload)

        assert response.status_code == 200
        print("RESPONSE:", response.text)
    

    def test_delete_snapshot(self, api_client, snapshot):
        storage_endpoint = f"{api_client.base_url}/storage/block_storage/snapshot/{snapshot}"
        response = api_client.delete(storage_endpoint)

        assert response.status_code == 200
        print("RESPONSE:", response.text)