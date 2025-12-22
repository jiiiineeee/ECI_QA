import pytest

class TestBucketPatch:
    def test_patch_team1_latest_bucket(self, api_client):
        # 내 버킷 목록 조회
        list_res = api_client.get(api_client.base_url)
        all_buckets = list_res.json()

        # "Team1" 필터링
        team1_buckets = [b for b in all_buckets if b.get('name', '').startswith("Team1")]
        if not team1_buckets:
            pytest.fail("대상 버킷이 없습니다.")

        target = team1_buckets[-1]
        
        # PATCH 요청
        url = f"{api_client.base_url}/{target['id']}"
        response = api_client.patch(url, json={"size_gib": 20})

        assert response.status_code == 200