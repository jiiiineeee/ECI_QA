import pytest

class TestError:
        def test_bs_error_409(self, api_client, block_storage_for_delete):# 이미 삭제된 블록 스토리지 삭제 시도
                storage_endpoint = f"{api_client.BASE_URL}/storage/block_storage/"f"{block_storage_for_delete}"
                
                response = api_client.delete(storage_endpoint) # 첫번째 삭제 시도
                print("STATUS_CODE:", response.status_code)
                assert response.status_code == 200

                response = api_client.delete(storage_endpoint) # 두번째 삭제 시도
                print("STATUS_CODE:", response.status_code)
                print("RESPONSE:", response.text)
                assert response.status_code == 409

        def test_snapshot_error_409_1(self, api_client, snapshot):# 이미 삭제중인 스냅샷 삭제 시도
                storage_endpoint = f"{api_client.BASE_URL}/storage/block_storage/snapshot/{snapshot}"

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

                storage_endpoint = f"{api_client.BASE_URL}/storage/block_storage/snapshot"
                response = api_client.post(storage_endpoint, json=payload)

                print("STATUS_CODE::", response.status_code)
                print("RESPONSE:", response.text)
                assert response.status_code == 409

        def test_snapshot_error_409_2(self, api_client):# id 형식은 올바르나 존재하지 않는 블록 스토리지 대상으로 스냅샷 생성 시도 
                payload = {
                "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
                "name":"snapshot-11",
                "block_storage_id":"12345678901234567890123456789012"
                }   

                storage_endpoint = f"{api_client.BASE_URL}/storage/block_storage/snapshot"
                response = api_client.post(storage_endpoint, json=payload)

                print("STATUS_CODE::", response.status_code)
                print("RESPONSE:", response.text)
                assert response.status_code == 409

        def test_snapshot_scheduler_error_409_1(self, api_client):# id 형식은 올바르나 존재하지 않는 블록 스토리지 대상으로 스냅샷 스케쥴러 생성 시도 
                payload = {
                "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
                "name":"snapshot-scheduler-t1",
                "block_storage_id": "123e4567-e89b-12d3-a456-426614174000",
                "cron_expression":"2 4 * * *",
                "max_snapshots":7,
                "tags":{}
                }   

                storage_endpoint = f"{api_client.BASE_URL}/storage/block_storage/snapshot_scheduler"
                response = api_client.post(storage_endpoint, json=payload)

                print("STATUS_CODE::", response.status_code)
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

                storage_endpoint = f"{api_client.BASE_URL}/storage/block_storage"
                response = api_client.post(storage_endpoint, json=payload)

                print("STATUS_CODE::", response.status_code)
                print("RESPONSE:", response.text)
                assert response.status_code == 422

        def test_snapshot_error_422_1(self, api_client):# id 형식이 올바르지 않은 블록 스토리지 대상으로 스냅샷 생성 시도
                payload = {
                "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
                "name":"snapshot-11",
                "block_storage_id":"123"
                }   

                storage_endpoint = f"{api_client.BASE_URL}/storage/block_storage/snapshot"
                response = api_client.post(storage_endpoint, json=payload)

                print("STATUS_CODE::", response.status_code)
                print("RESPONSE:", response.text)
                assert response.status_code == 422

        def test_snapshot_scheduler_error_422_1(self, api_client):# id 형식이 올바르지 않은 블록 스토리지 대상으로 스냅샷 스케쥴러 생성 시도
                payload = {
                "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
                "name":"snapshot-scheduler-t1",
                "block_storage_id":"123"
                }   

                storage_endpoint = f"{api_client.BASE_URL}/storage/block_storage/snapshot_scheduler"
                response = api_client.post(storage_endpoint, json=payload)

                print("STATUS_CODE::", response.status_code)
                print("RESPONSE:", response.text)
                assert response.status_code == 422