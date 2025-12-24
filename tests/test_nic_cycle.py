import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from api.network_api import NetworkAPI
from pages.main_page import MainPage

class TestNicCycle:
    @pytest.fixture(autouse=True)
    def setup(self, browser_open):
        self.main = MainPage(browser_open)

    def test_nic_cycle(self, network_api):
        response = network_api.post_network_api()
        assert response.status_code == 200 or 201, "post 요청 실패" 
        uuid = response.json().get("id")

        response = network_api.patch_network_api(uuid)
        assert response.status_code == 200 or 201, "patch 요청 실패"
        
        response = network_api.delete_network_api(uuid)
        assert response.status_code == 200 or 201, "delete 요청 실패"


