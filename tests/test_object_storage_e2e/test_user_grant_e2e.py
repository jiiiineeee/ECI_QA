from pages.main_page import MainPage
from selenium.webdriver.common.by import By

class TestUserGrantE2E:
    def test_user_permission_grant(self, browser_open):
        main_page = MainPage(browser_open)

        user_name = "t1-user"
        main_page.click_object_storage()
        main_page.click_user_menu()
        main_page.create_user(user_name)
        
        main_page.wait_until_active(user_name, menu_type="user")

        bucket_name = "t1-bucket"
        main_page.click_bucket_menu()
        main_page.create_bucket(bucket_name)

        main_page.wait_until_active(bucket_name, menu_type="bucket", max_retries=30)

        main_page.click_item_from_list(bucket_name) 
        main_page.create_permission_grant(user_name)

        #main_page.click_item_from_list(user_name)
        #main_page.update_permission_to_readonly()

        #updated_text = main_page.get_permission_text(user_name)
        #assert "읽기 전용" in updated_text, f"got {updated_text}"

        main_page.delete_all_and_verify(user_name)
        main_page.click_user_menu()

        user_elements = browser_open.find_elements(By.XPATH, f"//*[text()='{user_name}']")
        assert len(user_elements) == 0, f"{user_name} 사용자가 삭제되지 않았습니다."