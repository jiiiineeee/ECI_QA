import pytest

class TestBucketDelete:
    def test_delete_team1_latest_bucket(self, api_client):
        list_res = api_client.get(api_client.base_url)
        all_buckets = list_res.json()

        team1_buckets = [b for b in all_buckets if b.get('name', '').startswith("Team1")]

        if not team1_buckets:
            pytest.fail("삭제할 'Team1' 버킷이 존재하지 않습니다.")

        # 3. 마지막 버킷 선택
        target = team1_buckets[-1]
        bucket_id = target['id']
        bucket_name = target['name']

        url = f"{api_client.base_url}/{bucket_id}"
        response = api_client.delete(url)

        # 결과 검증
        assert response.status_code in [200, 202, 204], f"삭제 실패: {response.text}"