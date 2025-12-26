import pytest
import time
from tests.conftest import block_storage 

def wait_until_available(api_client, block_storage, timeout=30):
        for _ in range(timeout):
            r = api_client.get(
                f"{api_client.base_url}/storage/block_storage/{block_storage}"
            )
            
            status = r.json().get("status")
            if status == "prepared":
                return
            
            time.sleep(1)

        raise TimeoutError("Block storage not available")

class TestSnapshotScheduler:

    @pytest.fixture
    def snapshot_scheduler(self, api_client, block_storage):
        wait_until_available(api_client, block_storage, timeout=30)

        payload = {
            "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "name": "snapshot-scheduler-t1",
            "block_storage_id": block_storage,
            "cron_expression":"2 4 * * *",
            "max_snapshots":7
        }

        response = api_client.post(f"{api_client.base_url}/storage/block_storage/snapshot_scheduler", json=payload)
        response.raise_for_status()
        snapshot_scheduler_id = response.json()["id"]

        yield snapshot_scheduler_id
        
        api_client.delete(
            f"{api_client.base_url}/storage/block_storage/snapshot_scheduler/{snapshot_scheduler_id}"
        )
        
    def test_post_snapshot_scheduler(self, snapshot_scheduler):
        print("Created Snapshot Scheduler ID:", snapshot_scheduler)
        assert snapshot_scheduler is not None, snapshot_scheduler.response.text


    def test_get_snapshot(self, api_client):
        storage_endpoint = f"{api_client.base_url}/storage/block_storage/snapshot_scheduler"
        response = api_client.get(storage_endpoint)

        print("RESPONSE:", response.text)
        assert response.status_code == 200
    
    def test_patch_snapshot_scheduler(self, api_client, snapshot_scheduler):
        payload = {
            "name": "snapshot-scheduler-t1-1",
        }

        storage_endpoint = f"{api_client.base_url}/storage/block_storage/snapshot_scheduler/{snapshot_scheduler}"
        response = api_client.patch(storage_endpoint, json=payload)

        print("RESPONSE:", response.text)
        assert response.status_code == 200
    
    
    def test_delete_snapshot_scheduler(self, api_client, snapshot_scheduler):
        storage_endpoint = f"{api_client.base_url}/storage/block_storage/snapshot_scheduler/{snapshot_scheduler}"
        response = api_client.delete(storage_endpoint)

        print("RESPONSE:", response.text)
        assert response.status_code == 200

    def test_snapshot_scheduler_error_409_1(self, api_client):# id 형식은 올바르나 존재하지 않는 블록 스토리지 대상으로 스냅샷 스케쥴러 생성 시도 
        payload = {
            "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "name":"snapshot-scheduler-t1",
            "block_storage_id": "123e4567-e89b-12d3-a456-426614174000",
            "cron_expression":"2 4 * * *",
            "max_snapshots":7,
            "tags":{}
        }   

        storage_endpoint = f"{api_client.base_url}/storage/block_storage/snapshot_scheduler"
        response = api_client.post(storage_endpoint, json=payload)

        print("STATUS_CODE::", response.status_code)
        print("RESPONSE:", response.text)
        assert response.status_code == 409

    def test_snapshot_scheduler_error_422_1(self, api_client):# id 형식이 올바르지 않은 블록 스토리지 대상으로 스냅샷 스케쥴러 생성 시도
        payload = {
            "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "name":"snapshot-scheduler-t1",
            "block_storage_id":"123"
        }   

        storage_endpoint = f"{api_client.base_url}/storage/block_storage/snapshot_scheduler"
        response = api_client.post(storage_endpoint, json=payload)

        print("STATUS_CODE::", response.status_code)
        print("RESPONSE:", response.text)
        assert response.status_code == 422