import pytest

class TestBucket:
    @pytest.mark.run(order=1)
    def test_create_bucket_simple(self, api_client, get_next_name):
        new_name = get_next_name("bucket")
        
        payload = {
            "name": new_name,
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "size_gib": 10,
            "tags": {}
        }
        
        endpoint = f"{api_client.base_url}/storage/object_storage"
        response = api_client.post(endpoint, json=payload)
        assert response.status_code in [200, 201]
