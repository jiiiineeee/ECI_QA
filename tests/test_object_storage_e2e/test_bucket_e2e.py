from pages.main_page import MainPage

class Testbuckete2e:
    def test_navigate_to_buckets(self, browser_open):
        main_page = MainPage(browser_open)

        main_page.click_object_storage() 
        main_page.click_bucket_menu()

        assert main_page.is_bucket_page_visible(), "버킷 페이지 이동 실패"

        #---- 버킷 생성 ----
        main_page.click_create_bucket_button()
    
        bucket_name = "team1-2025"
        main_page.enter_bucket_name(bucket_name)
        main_page.submit_bucket_creation()

        assert main_page.is_bucket_created_successfully(), "버킷 생성 실패"

        #---- 버킷 이름 수정 ----
        main_page.click_edit_button()
        
        new_bucket_name = "team1-2026"
        main_page.update_bucket_name(new_bucket_name)
        main_page.click_save_button()

        updated_title = main_page.get_bucket_title_text(new_bucket_name)
        assert updated_title == new_bucket_name, f"수정 후 이름 불일치: {updated_title}"

        # ---- 버킷 삭제 ----
        main_page.delete_bucket()
        assert main_page.is_delete_success_message_displayed(), "삭제 성공 메시지가 표시되지 않음"
        
        main_page.click_bucket_menu() 
        
        assert main_page.is_bucket_gone_from_list(new_bucket_name), f"리스트에 {new_bucket_name}이 남아있음"