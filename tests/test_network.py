import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from api.network_api import NetworkAPI
from pages.main_page import MainPage

class TestNIC:
    @pytest.fixture(autouse=True)
    def setup(self, browser_open):
        self.main = MainPage(browser_open)
        self.endpoint = "network_interface"

    def test_post_nic(self, network_api):
        response = network_api.post_network_api(self.endpoint)
        assert response.status_code == 200, "post 요청 실패" 
        uuid = response.json().get("id")
        network_api.delete_network_api(self.endpoint, uuid)

    def test_patch_nic(self, network_api, create_uuid):
        response = network_api.patch_network_api(self.endpoint, uuid=create_uuid)

        assert response.status_code == 200, "patch 요청 실패"

    def test_delete_nic(self, network_api, create_uuid):
        response = network_api.delete_network_api(self.endpoint, uuid=create_uuid)

        assert response.status_code == 200, "delete 요청 실패"

class TestSubnet:
    @pytest.fixture(autouse=True)
    def setup(self, browser_open):
        self.main = MainPage(browser_open)
        self.endpoint = "subnet"
    
    def test_post_subnet(self, network_api):
        response = network_api.post_network_api(self.endpoint,
                                                name="team1_test_subnet")
        assert response.status_code == 200, "post 요청 실패" 
    
    def test_patch_nic(self, network_api, create_uuid):
        response = network_api.patch_network_api(create_uuid)

        assert response.status_code == 200, "patch 요청 실패"

    def test_delete_nic(self, network_api, create_uuid):
        response = network_api.delete_network_api(create_uuid)

        assert response.status_code == 200, "delete 요청 실패"

class TestVN:
    @pytest.fixture(autouse=True)
    def setup(self, browser_open):
        self.main = MainPage(browser_open)