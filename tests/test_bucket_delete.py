import pytest

class TestBucketDelete:
    @pytest.mark.run(order=9)
    def test_delete_team1_latest_bucket(self, api_client):
        storage_endpoint = f"{api_client.base_url}/storage/object_storage"

        # 버킷 목록 조회
        list_res = api_client.get(storage_endpoint)
        
        # 목록 조회 성공 여부 확인
        if list_res.status_code != 200:
            pytest.fail(f"목록 조회 실패: {list_res.text}")
            
        all_buckets = list_res.json()

        # "Team1"으로 시작하는 버킷 필터링
        team1_buckets = [b for b in all_buckets if isinstance(b, dict) and b.get('name', '').startswith("Team1")]

        if not team1_buckets:
            pytest.fail("삭제할 'Team1' 버킷이 존재하지 않습니다.")

        # 가장 최근 생성된 버킷 선택
        target = team1_buckets[-1]
        bucket_id = target['id']
        bucket_name = target['name']

        delete_url = f"{storage_endpoint}/{bucket_id}"
        response = api_client.delete(delete_url)

        assert response.status_code in [200, 202, 204], f"삭제 실패: {response.text}"