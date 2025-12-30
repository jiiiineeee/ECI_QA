from pages.main_page import MainPage

class TestUsere2e:
    def test_user_full_lifecycle(self, browser_open):
        main_page = MainPage(browser_open)

        # 1. 사용자 메뉴 진입
        main_page.click_object_storage()
        main_page.click_user_menu()

        # 2. 사용자 생성
        user_name = "user-2025"
        main_page.create_user(user_name)
        
        # [변경점] 생성 후 리스트 화면으로 전환되기를 기다림
        # URL이 /users 로 유지되거나 리스트의 특정 요소가 보일 때까지 대기
        main_page.wait_url_contains("users") 
        
        # 3. 리스트에서 방금 만든 유저 클릭해서 상세 페이지 진입
        main_page.click_user_from_list(user_name)
        assert main_page.wait_url_contains("users/"), "상세 페이지 진입 실패"

        # 4. 사용자 수정 (상세 페이지에서 수행)
        new_user_name = "user-2026"
        main_page.update_user_name(new_user_name)
        
        # 수정 후 타이틀 확인
        updated_title = main_page.get_bucket_title_text(new_user_name)
        assert updated_title == new_user_name, f"수정 후 이름 불일치: {updated_title}"

        # 5. 사용자 삭제
        main_page.delete_user_and_wait(new_user_name)
        assert main_page.is_bucket_gone_from_list(new_user_name), f"{new_user_name} 삭제안됨"