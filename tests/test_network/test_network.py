import os
import pytest
from utils.logger import Log

get_uri = "?skip=0&count=20"

class TestNIC:
    endpoint = "network_interface"

    def test_post_nic(self, network_api, create_subnet_uuid):
        payload = network_api.base_payload(
            attached_subnet_id=create_subnet_uuid["id"]
        )
        response = network_api.post_network_api(TestNIC.endpoint, **payload)
        Log.d(f"Response Status: {response.status_code}")
        uuid = response.json().get("id")
        network_api.delete_network_api(self.endpoint, uuid)
        assert response.status_code == 200, f"post 요청 실패: {response.text}"

    def test_get_nic(self, network_api):
        response = network_api.get_network_api(endpoint=f"{TestNIC.endpoint}{get_uri}")
        assert response.status_code == 200, "get 요청 실패"
        ids = response.json()
        assert isinstance(ids, list)

    def test_patch_nic(self, network_api, create_nic_uuid):
        uuid = create_nic_uuid["id"] if isinstance(create_nic_uuid, dict) else create_nic_uuid
        response = network_api.patch_network_api(TestNIC.endpoint, uuid, name="team1-test-nic-patched")
        assert response.status_code == 200, "patch 요청 실패"

    def test_delete_nic(self, network_api, create_nic_uuid):
        uuid = create_nic_uuid["id"] if isinstance(create_nic_uuid, dict) else create_nic_uuid
        response = network_api.delete_network_api(TestNIC.endpoint, uuid)
        assert response.status_code == 200, "delete 요청 실패"

class TestSubnet:
    endpoint = "subnet"
    
    def test_post_subnet(self, network_api, create_vn_uuid):
        payload = network_api.base_payload(
            attached_network_id=create_vn_uuid["id"]
        )
        subnet_response = network_api.post_network_api(TestSubnet.endpoint, **payload)
        assert subnet_response.status_code == 200, "post 요청 실패" 
        uuid = subnet_response.json().get("id")
        network_api.delete_network_api(self.endpoint, uuid)
    
    def test_get_subnet(self, network_api):
        response = network_api.get_network_api(endpoint=f"{TestSubnet.endpoint}{get_uri}")
        assert response.status_code == 200, "get 요청 실패"
        ids = response.json()
        assert isinstance(ids, list)
    
    def test_patch_subnet(self, network_api, create_subnet_uuid, create_vn_uuid):
        uuid = create_subnet_uuid["id"]
        response = network_api.patch_network_api(TestSubnet.endpoint, uuid, name="team1-sbn-patch-test")
        assert response.status_code == 200, "patch 요청 실패"

    def test_delete_subnet(self, network_api, create_subnet_uuid, create_vn_uuid):
        uuid = create_subnet_uuid["id"]
        response = network_api.delete_network_api(TestSubnet.endpoint, uuid)
        assert response.status_code == 200, "delete 요청 실패"
    

class TestVN:
    endpoint = "virtual_network"
    
    def test_post_vn(self, network_api):
        payload = network_api.base_payload()
        response = network_api.post_network_api(TestVN.endpoint, **payload)
        assert response.status_code == 200, f"200 응답 실패: {response.text}"
        
        uuid = response.json().get("id")
        if uuid:
            network_api.delete_network_api(self.endpoint, uuid)
    
    def test_get_vn(self, network_api):
        response = network_api.get_network_api(endpoint=f"{TestVN.endpoint}{get_uri}")
        assert response.status_code == 200, "get 요청 실패"
        ids = response.json()
        assert isinstance(ids, list)
    
    def test_patch_vn(self, network_api, create_vn_uuid):
        vn_id = create_vn_uuid["id"]
        response = network_api.patch_network_api(TestVN.endpoint, vn_id)
        assert response.status_code == 200, "patch 요청 실패"

    def test_delete_vn(self, network_api, create_vn_uuid):
        vn_id = create_vn_uuid["id"]
        response = network_api.delete_network_api(TestVN.endpoint, vn_id)
        assert response.status_code == 200, "delete 요청 실패"
