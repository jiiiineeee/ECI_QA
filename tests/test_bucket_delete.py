class TestBucketDelete:
    def test_delete_team1_bucket(self, api_client, team1_bucket_manager):
        bucket = team1_bucket_manager() 
        
        bucket_id = bucket.get('id')
        bucket_name = bucket.get('name')

        delete_url = f"{api_client.base_url}/storage/object_storage/{bucket_id}"
        response = api_client.delete(delete_url)

        assert response.status_code in [200, 202, 204]
        #print(f"\n[SUCCESS] 버킷 삭제 완료: {bucket_name}")