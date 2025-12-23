import pytest

class TestUser:
    @pytest.mark.run(order=2)
    def test_create_user(self, api_client, get_next_name):
        new_name = get_next_name("user")
        
        payload = {
            "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "name": new_name,
            "tags": {}
        }

        endpoint = f"{api_client.base_url}/storage/object_storage/user"
        response = api_client.post(endpoint, json=payload)
        assert response.status_code == 200