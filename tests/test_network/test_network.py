import os
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from api.network_api import NetworkAPI
from pages.main_page import MainPage
from utils import utils
from dotenv import load_dotenv
from data.network_payloads import (
    allow_all_rule,
    create_public_ip_payload,
    detach_public_ip_payload,
)

get_uri = "?skip=0&count=20"
payload = {}

class TestNIC:
    endpoint = "network_interface"

    def test_post_nic(self, network_api, create_subnet_uuid):
        try:   
            payload["attached_subnet_id"] = create_subnet_uuid
            response = network_api.post_network_api(TestNIC.endpoint, **payload)
            assert response.status_code == 200, "post 요청 실패" 
            uuid = response.json().get("id")
            network_api.delete_network_api(self.endpoint, uuid)
        except Exception as e:
            raise e

    def test_get_nic(self, network_api):
        response = network_api.get_network_api(endpoint=f"{TestNIC.endpoint}{get_uri}")
        assert response.status_code == 200, "get 요청 실패"
        ids = response.json()
        assert isinstance(ids,list)

    def test_patch_nic(self, network_api, create_nic_uuid):
        try:
            uuid = create_nic_uuid
            response = network_api.patch_network_api(TestNIC.endpoint, uuid, name="team1-test-nic-patched")
            assert response.status_code == 200, "patch 요청 실패"
        except Exception as e:
            raise e

    def test_delete_nic(self, network_api, create_nic_uuid):
        try:
            uuid = create_nic_uuid
            response = network_api.delete_network_api(TestNIC.endpoint, uuid)
            assert response.status_code == 200, "delete 요청 실패"
        
        except Exception as e:
            raise e

class TestSubnet:
    endpoint = "subnet"
    
    def test_post_subnet(self, network_api, create_vn_uuid):
        try:
            payload["attached_network_id"] = create_vn_uuid
            subnet_response = network_api.post_network_api(TestSubnet.endpoint, **payload)
            assert subnet_response.status_code == 200, "post 요청 실패" 
            uuid = subnet_response.json().get("id")
            network_api.delete_network_api(self.endpoint, uuid)
        
        except Exception as e:
            print("오류 발생 {e}")
            raise e
    
    def test_get_subnet(self, network_api):
        response = network_api.get_network_api(endpoint=f"{TestSubnet.endpoint}{get_uri}")
        assert response.status_code == 200, "get 요청 실패"
        ids = response.json()
        assert isinstance(ids,list)
    
    def test_patch_subnet(self, network_api, create_subnet_uuid, create_vn_uuid):
        try:
            payload["attached_network_id"] = create_vn_uuid
            uuid = create_subnet_uuid
            response = network_api.patch_network_api(TestSubnet.endpoint, uuid, name="team1-sbn-patch-test")
            print(response)
            assert response.status_code == 200, "patch 요청 실패"
        
        except Exception as e:
            print(f"오류 발생 {e}")
            raise e

    def test_delete_subnet(self, network_api, create_subnet_uuid, create_vn_uuid):
        try:
            payload["attached_network_id"] = create_vn_uuid
            uuid = create_subnet_uuid
            response = network_api.delete_network_api(TestSubnet.endpoint, uuid)
            assert response.status_code == 200, "delete 요청 실패"
        
        except Exception as e:
            print(f"오류 발생 {e}")
            raise e

class TestVN:
    endpoint = "virtual_network"
    
    def test_post_vn(self, network_api):
        try:
            response = network_api.post_network_api(TestVN.endpoint, **payload)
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
        response = network_api.get_network_api(endpoint=f"{TestVN.endpoint}{get_uri}")
        assert response.status_code == 200, "get 요청 실패"
        ids = response.json()
        assert isinstance(ids,list)
    
    def test_patch_vn(self, network_api, create_vn_uuid):
        try:
            vn_id = create_vn_uuid
            response = network_api.patch_network_api(TestVN.endpoint, vn_id)
            assert response.status_code == 200, "patch 요청 실패"
        except Exception as e:
            raise e

    def test_delete_vn(self, network_api, create_vn_uuid):
        try:
            vn_id = create_vn_uuid
            response = network_api.delete_network_api(TestVN.endpoint, vn_id)
            assert response.status_code == 200, "delete 요청 실패"
        except Exception as e:
            raise e
