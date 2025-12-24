import pytest

class TestBucketList: #get
    def test_get_bucket_list_details(self, api_client):
        endpoint = f"{api_client.base_url}/storage/object_storage"
        params = {"count": 50}

        response = api_client.get(endpoint, params=params)
        assert response.status_code == 200
        
        buckets = response.json()
        assert isinstance(buckets, list)

        if not buckets:
            pytest.skip("목록에 조회된 버킷이 없습니다.")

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
            
            # 필수 설정 정보 확인
            assert "size_gib" in bucket, f"용량 정보 누락: {bucket['name']}"

class TestBucket: #post
    def test_create_bucket_simple(self, api_client, get_next_name):
        endpoint = f"{api_client.base_url}/storage/object_storage"
        
        for i in range(3):
            new_name = get_next_name("bucket")
    
            payload = {
                "name": new_name,
                "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
                "size_gib": 10,
                "tags": {}
            }
            
            response = api_client.post(endpoint, json=payload)
            
            # 에러가 나면 다른 이름을 생성
            if response.status_code == 409:
                #print(f"\n이름 중복 발생 ({new_name}), 다른 랜덤 이름으로 재시도")
                continue
            break

        assert response.status_code in [200, 201], f"생성 실패: {response.text}"
        
        #res_data = response.json()
        #print(f"\n생성된 버킷 이름: {new_name}, ID: {res_data.get('id')}")

class TestBucketPatch: #patch
    def test_patch_team1_bucket_size(self, api_client, team1_bucket_manager):
        target_bucket = team1_bucket_manager()
        bucket_id = target_bucket.get('id')
        #bucket_name = target_bucket.get('name')

        #print(f"\n[INFO] 패치 대상 버킷: {bucket_name} (ID: {bucket_id})")

        # PATCH
        patch_url = f"{api_client.base_url}/storage/object_storage/{bucket_id}"
        payload = {"size_gib": 20}
        
        patch_response = api_client.patch(patch_url, json=payload)
        assert patch_response.status_code in [200, 204], f"PATCH 실패: {patch_response.text}"

        get_response = api_client.get(patch_url)
        updated_data = get_response.json()
        
        assert updated_data.get('size_gib') == 20
        #print(f"버킷 사이즈 변경 완료: 10 -> {updated_data.get('size_gib')}")

        # 이 테스트가 끝나면 team1_bucket_manager가 이 버킷을 자동으로 지워줍니다.


class TestBucketDelete: #delete
    def test_delete_team1_bucket(self, api_client, team1_bucket_manager):
        bucket = team1_bucket_manager() 
        
        bucket_id = bucket.get('id')
        bucket_name = bucket.get('name') 

        #print(f"\n삭제 시도할 버킷: {bucket_name} (ID: {bucket_id})")

        # 삭제 요청
        delete_url = f"{api_client.base_url}/storage/object_storage/{bucket_id}"
        response = api_client.delete(delete_url)

        assert response.status_code in [200, 202, 204], f"삭제 실패: {response.text}"
        
        # pixture의 자동 삭제 목록에서 제외 (중복 삭제 방지)
        if "remove_from_manager" in bucket:
            bucket["remove_from_manager"]()

        #print(f"버킷 삭제 완료: {bucket_name}")