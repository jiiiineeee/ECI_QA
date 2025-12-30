import pytest
from data.object_payload import get_bucket_create_payload, get_bucket_update_payload

@pytest.fixture

def bucket_cleanup_list(api_client):
    created_bucket_ids = []

    yield created_bucket_ids 

    for b_id in created_bucket_ids:
            delete_url = f"{api_client.base_url}/storage/object_storage/{b_id}"
            response = api_client.delete(delete_url)
            assert response.status_code in [200, 202, 204], f"\nBucket {b_id} 삭제 실패"
          
class TestBucketList: #Get
    def test_get_bucket_list_details(self, api_client):
        endpoint = f"{api_client.base_url}/storage/object_storage"
        params = {"count": 50}

        response = api_client.get(endpoint, params=params)
        assert response.status_code == 200
        
        buckets = response.json()
        assert isinstance(buckets, list)

        if not buckets:
            pytest.skip("조회된 버킷이 없음")

        for bucket in buckets:
            # 기본 식별 정보 필드 존재 여부 확인
            assert "id" in bucket, f"ID 필드 누락: {bucket.get('name', 'Unknown')}"
            assert "name" in bucket, "버킷 이름 필드 누락"
            assert "bucket_name" in bucket, "시스템용 버킷 네임 필드 누락"
            
            # 'activated'뿐만 아니라 삭제 중이거나 생성 중인 상태도 허용
            allowed_statuses = ["activated", "deleting", "requested", "activating", "error"]
            current_status = bucket.get("status")
            
            assert current_status in allowed_statuses, \
                f"버킷 {bucket['name']}의 상태가 정의되지 않은 값임: {current_status}"
            
            assert "size_gib" in bucket, f"용량 정보 누락: {bucket['name']}"

class TestBucket: #Post
    def test_create_bucket_simple(self, api_client, get_next_name, bucket_cleanup_list):
        endpoint = f"{api_client.base_url}/storage/object_storage"
        
        response = None
        for i in range(3):
            new_name = get_next_name("bucket")
            payload = get_bucket_create_payload(new_name)
            response = api_client.post(endpoint, json=payload)
            
            if response.status_code == 409:
                continue
            break

        assert response.status_code in [200, 201], f"생성 실패: {response.text}"
        
        res_data = response.json()
        if "id" in res_data:
            bucket_cleanup_list.append(res_data["id"])

class TestBucketPatch: #patch
    def test_patch_team1_bucket_size(self, api_client, team1_bucket_manager):
        target_bucket = team1_bucket_manager()
        bucket_id = target_bucket.get('id')
   
        patch_url = f"{api_client.base_url}/storage/object_storage/{bucket_id}"
        payload = {"size_gib": 20}
        
        patch_response = api_client.patch(patch_url, json=payload)
        assert patch_response.status_code in [200, 204], f"PATCH 실패: {patch_response.text}"

        get_response = api_client.get(patch_url)
        updated_data = get_response.json()
        
        assert updated_data.get('size_gib') == 20

class TestBucketDelete: #Delete
    def test_delete_team1_bucket(self, api_client, team1_bucket_manager):
        bucket = team1_bucket_manager() 
        
        bucket_id = bucket.get('id')

        delete_url = f"{api_client.base_url}/storage/object_storage/{bucket_id}"
        response = api_client.delete(delete_url)

        assert response.status_code in [200, 202, 204], f"삭제 실패: {response.text}"
        
        # pixture의 자동 삭제 목록에서 제외 (중복 삭제 방지)
        if "remove_from_manager" in bucket:
            bucket["remove_from_manager"]()
