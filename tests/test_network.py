import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from api.network_api import NetworkAPI
from pages.main_page import MainPage
from utils import utils

class TestNIC:
    @pytest.fixture(autouse=True)
    def setup(self, browser_open):
        self.endpoint = "network_interface"
        self.get_uri = "?skip=0&count=20"
        self.payload = {
            "name": f"team1-test-",
            "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
            "dr":"false"
        }

    def test_post_nic(self, network_api, create_subnet_uuid):
        try:   
            self.payload["attached_subnet_id"] = create_subnet_uuid
            response = network_api.post_network_api(self.endpoint, **self.payload)
            assert response.status_code == 200, "post 요청 실패" 
            uuid = response.json().get("id")
            network_api.delete_network_api(self.endpoint, uuid)
        except Exception as e:
            raise e

    def test_get_nic(self, network_api):
        response = network_api.get_network_api(endpoint=f"{self.endpoint}{self.get_uri}")
        assert response.status_code == 200, "get 요청 실패"
        ids = response.json()
        assert isinstance(ids,list)



    def test_patch_nic(self, network_api, create_nic_uuid):
        try:
            uuid = create_nic_uuid
            response = network_api.patch_network_api(self.endpoint, uuid, name="team1-test-nic-patched")
            assert response.status_code == 200, "patch 요청 실패"
        except Exception as e:
            raise e

    def test_delete_nic(self, network_api, create_nic_uuid):
        try:
            uuid = create_nic_uuid
            response = network_api.delete_network_api(self.endpoint, uuid)
            assert response.status_code == 200, "delete 요청 실패"
        
        except Exception as e:
            raise e

class TestSubnet:
    @pytest.fixture(autouse=True)
    def setup(self, browser_open):
        self.main = MainPage(browser_open)
        self.endpoint = "subnet"
        self.vn_endpoint = "virtual_network"
        self.get_uri = "?skip=0&count=20"
        self.payload = {
            "name":"team1_test_subnet",
            "purpose":"virtual_machine",
            "network_gw":"192.168.0.1/24",
        }
    
    def test_post_subnet(self, network_api, create_vn_uuid):
        try:
            self.payload["attached_network_id"] = create_vn_uuid
            subnet_response = network_api.post_network_api(self.endpoint, **self.payload)
            assert subnet_response.status_code == 200, "post 요청 실패" 
            uuid = subnet_response.json().get("id")
            network_api.delete_network_api(self.endpoint, uuid)
        
        except Exception as e:
            print("오류 발생 {e}")
            raise e
    
    def test_get_subnet(self, network_api):
        response = network_api.get_network_api(endpoint=f"{self.endpoint}{self.get_uri}")
        assert response.status_code == 200, "get 요청 실패"
        ids = response.json()
        assert isinstance(ids,list)
    
    def test_patch_subnet(self, network_api, create_subnet_uuid, create_vn_uuid):
        try:
            self.payload["attached_network_id"] = create_vn_uuid
            uuid = create_subnet_uuid
            response = network_api.patch_network_api(self.endpoint, uuid, name="team1-sbn-patch-test")
            print(response)
            assert response.status_code == 200, "patch 요청 실패"
        
        except Exception as e:
            print("오류 발생 {e}")
            raise e

    def test_delete_subnet(self, network_api, create_subnet_uuid, create_vn_uuid):
        try:
            self.payload["attached_network_id"] = create_vn_uuid
            uuid = create_subnet_uuid
            response = network_api.delete_network_api(self.endpoint, uuid)
            assert response.status_code == 200, "delete 요청 실패"
        
        except Exception as e:
            print("오류 발생")
            raise e

class TestVN:
    @pytest.fixture(autouse=True)
    def setup(self, browser_open):
        self.main = MainPage(browser_open)
        self.endpoint = "virtual_network"
        self.get_uri = "?skip=0&count=20"
        self.payload = {
            "name":"team1_test_vn",
            "network_cidr":"192.168.0.0/16"
        }
    
    def test_post_vn(self, network_api):
        try:
            response = network_api.post_network_api(self.endpoint, **self.payload)
            if response.status_code not in [200, 201]:
                raise Exception("200 응답 실패")
        except Exception as e:
            raise e
        assert response.status_code == 200
        uuid = response.json().get("id")
        if uuid:
            network_api.delete_network_api(self.endpoint, uuid)
        print(response)

    
    def test_get_vn(self, network_api):
        response = network_api.get_network_api(endpoint=f"{self.endpoint}{self.get_uri}")
        assert response.status_code == 200, "get 요청 실패"
        ids = response.json()
        assert isinstance(ids,list)
    
    def test_patch_vn(self, network_api, create_vn_uuid):
        try:
            vn_id = create_vn_uuid
            response = network_api.patch_network_api(self.endpoint, vn_id)
            assert response.status_code == 200, "patch 요청 실패"
        except Exception as e:
            raise e

    def test_delete_vn(self, network_api, create_vn_uuid):
        try:
            vn_id = create_vn_uuid
            response = network_api.delete_network_api(self.endpoint, vn_id)
            assert response.status_code == 200, "delete 요청 실패"
        except Exception as e:
            raise e
    