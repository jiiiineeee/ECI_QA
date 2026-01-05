import pytest
import time

from data.block_storage_payload import edit_snapshot_scheduler_payload


class TestSnapshotScheduler:

    def test_post_snapshot_scheduler(self, snapshot_scheduler):
        print("Created Snapshot Scheduler ID:", snapshot_scheduler)
        assert snapshot_scheduler is not None, snapshot_scheduler.response.text


    def test_get_snapshot(self, api_client):
        storage_endpoint = f"{api_client.BASE_URL}/storage/block_storage/snapshot_scheduler"
        response = api_client.get(storage_endpoint)

        print("RESPONSE:", response.text)
        assert response.status_code == 200
    
    def test_patch_snapshot_scheduler(self, api_client, snapshot_scheduler):
        payload = edit_snapshot_scheduler_payload()

        storage_endpoint = f"{api_client.BASE_URL}/storage/block_storage/snapshot_scheduler/{snapshot_scheduler}"
        response = api_client.patch(storage_endpoint, json=payload)

        print("RESPONSE:", response.text)
        assert response.status_code == 200
    
    
    def test_delete_snapshot_scheduler(self, api_client, snapshot_scheduler):
        storage_endpoint = f"{api_client.BASE_URL}/storage/block_storage/snapshot_scheduler/{snapshot_scheduler}"
        response = api_client.delete(storage_endpoint)

        print("RESPONSE:", response.text)
        assert response.status_code == 200
