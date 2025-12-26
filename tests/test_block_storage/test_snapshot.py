import pytest
import time
from tests.conftest import block_storage

def wait_until_available(api_client, block_storage, timeout=30):
        for _ in range(timeout): # 생성한 블록 스토리지 준비 완료 대기
            r = api_client.get(
                f"{api_client.base_url}/storage/block_storage/{block_storage}"
            )
            
            status = r.json().get("status")
            if status == "prepared":
                return
            
            time.sleep(1)

        raise TimeoutError("Block storage not available")

def wait_until_deleted(api_client, snapshot_id, timeout=30):
        for _ in range(timeout): # 삭제한 스냅샷 삭제 완료 대기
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
        wait_until_deleted(api_client, snapshot_id, timeout=30) # 스냅샷 삭제 완료 대기 이후 block_storage에서 블록 스토리지 삭제

    def test_post_snapshot(self, snapshot):
        print("Created Snapshot ID:", snapshot)
        assert snapshot is not None, snapshot.response.text

    def test_get_snapshot(self, api_client):
        storage_endpoint = f"{api_client.base_url}/storage/block_storage/snapshot"
        response = api_client.get(storage_endpoint)

        print("RESPONSE:", response.text)
        assert response.status_code == 200


    def test_patch_snapshot(self, api_client, snapshot):
        payload = {
            "name": "snapshot-t1-1",
        }


        storage_endpoint = f"{api_client.base_url}/storage/block_storage/snapshot/"f"{snapshot}"
        response = api_client.patch(storage_endpoint, json=payload)

        print("RESPONSE:", response.text)
        assert response.status_code == 200
    

    def test_delete_snapshot(self, api_client, snapshot):
        storage_endpoint = f"{api_client.base_url}/storage/block_storage/snapshot/{snapshot}"
        response = api_client.delete(storage_endpoint)

        print("RESPONSE:", response.text)
        assert response.status_code == 200
    

    def test_snapshot_error_409_1(self, api_client, snapshot):# 이미 삭제중인 스냅샷 삭제 시도
        storage_endpoint = f"{api_client.base_url}/storage/block_storage/snapshot/{snapshot}"

        response = api_client.delete(storage_endpoint)
        print("STATUS_CODE:", response.status_code)
        assert response.status_code == 200

        response = api_client.delete(storage_endpoint)
        print("STATUS_CODE:", response.status_code)
        print("RESPONSE:", response.text)
        assert response.status_code == 409

    def test_snapshot_error_409_2(self, api_client):# id 형식은 올바르나 존재하지 않는 블록 스토리지 대상으로 스냅샷 생성 시도 
        payload = {
            "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "name":"snapshot-11",
            "block_storage_id":"12345678901234567890123456789012"
        }   

        storage_endpoint = f"{api_client.base_url}/storage/block_storage/snapshot"
        response = api_client.post(storage_endpoint, json=payload)

        print("STATUS_CODE::", response.status_code)
        print("RESPONSE:", response.text)
        assert response.status_code == 409

    def test_snapshot_error_422_1(self, api_client):# id 형식이 올바르지 않은 블록 스토리지 대상으로 스냅샷 생성 시도
        payload = {
            "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "name":"snapshot-11",
            "block_storage_id":"123"
        }   

        storage_endpoint = f"{api_client.base_url}/storage/block_storage/snapshot"
        response = api_client.post(storage_endpoint, json=payload)

        print("STATUS_CODE::", response.status_code)
        print("RESPONSE:", response.text)
        assert response.status_code == 422




    
        