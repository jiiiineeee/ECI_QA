import pytest

class TestBucketPatch:
    @pytest.mark.run(order=4)
    def test_patch_team1_latest_bucket(self, api_client):
        storage_endpoint = f"{api_client.base_url}/storage/object_storage"

        # 버킷 목록 조회
        list_res = api_client.get(storage_endpoint)
        
        if list_res.status_code != 200:
            pytest.fail(f"목록 조회 실패 상태코드: {list_res.status_code}, 응답내용: {list_res.text}")
            
        all_buckets = list_res.json()

        team1_buckets = [b for b in all_buckets if isinstance(b, dict) and b.get('name', '').startswith("Team1")]
        
        if not team1_buckets:
            pytest.fail("수정할 Team1 대상 버킷이 없습니다.")

        target = team1_buckets[-1]
        
        url = f"{storage_endpoint}/{target['id']}"
        response = api_client.patch(url, json={"size_gib": 20})

        assert response.status_code in [200, 204], f"수정 실패: {response.text}"