import pytest
from tests.test_object_storage_e2e.e2e_object_page import E2EObjectPage
from utils.logger import Log

class TestDashboardE2E:
    @pytest.fixture(autouse=True)
    def setup(self, browser_open):
        self.driver = browser_open
        self.e2e_page = E2EObjectPage(self.driver)

    def test_os001_view_dashboard(self):
        self.e2e_page.go_to_dashboard()
        assert self.e2e_page.verify_url("dashboard") == True

    def test_os002_view_bucket_list(self):
        self.e2e_page.go_to_bucket_list()
        assert self.e2e_page.bucket_list_displayed() == True

    def test_os006_view_user_list(self):
        self.e2e_page.go_to_user_list()    
        assert self.e2e_page.user_list_displayed() == True