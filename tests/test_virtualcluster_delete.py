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

class TestVirtualClusterDelete:
    def test_delete_vc(self, api_client, created_vc):
        vc_id = created_vc
        endpoint = f"{api_client.base_url}/compute/virtual_cluster/{vc_id}"

        response = api_client.delete(endpoint)
        print(response.status_code)
        assert response.status_code in [200, 202, 204], f"삭제 실패: {response.text}"
