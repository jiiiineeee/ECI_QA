import pytest
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.keys import Keys
from api.sample_api import UserAPI
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.base_page import BasePage
from utils import locator
import os

class TestVirtualClusterGet:
    def test_get_vc_list(self, api_client):
        # vc 목록 조회
        endpoint = f"{api_client.base_url}/compute/virtual_cluster"

        response = api_client.get(endpoint)
        assert response.status_code == 200

        vc_list = response.json()
        assert isinstance(vc_list, list)

    def test_get_vc(self, api_client, created_vc):
        # 생성된 VC id가 목록에 있는지 확인
        endpoint =  f"{api_client.base_url}/compute/virtual_cluster/{created_vc}"
        response = api_client.get(endpoint)
        
        assert response.status_code == 200
        assert response.json()["id"] == created_vc