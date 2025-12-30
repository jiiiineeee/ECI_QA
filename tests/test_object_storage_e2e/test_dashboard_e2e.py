from pages.main_page import MainPage

class Testdashboarde2e:
    def test_navigate_to_dashboard(self, browser_open):
        main_page = MainPage(browser_open)

        main_page.click_object_storage()
        main_page.click_dashboard()

        assert "dashboard" in browser_open.current_url
        assert main_page.is_dashboard_visible(), "대시보드 화면으로 이동 실패"