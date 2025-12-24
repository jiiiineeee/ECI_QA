class TestBucketDelete:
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