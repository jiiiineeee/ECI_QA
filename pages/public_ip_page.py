import re
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from utils import locator


class PublicIPPage(BasePage):
    """
    공인 IP E2E Page Object
    - NET-IP-01 생성
    - NET-IP-02/03 UI 확인
    - NET-IP-04 삭제
    """

    # ======================================================
    # page load
    # ======================================================

    def wait_page_loaded(self):
        """
        공인 IP 목록 페이지 로드 완료 판단
        """
        self.wait.until(
            EC.visibility_of_element_located(locator.CREATE_ICON)
        )

    # ======================================================
    # NET-IP-01 생성
    # ======================================================

    def click_create(self):
        """
        + 아이콘이 들어있는 생성 버튼 클릭
        """
        icon = self.wait.until(
            EC.element_to_be_clickable(locator.CREATE_ICON)
        )
        icon.find_element(By.XPATH, "./ancestor::button").click()

    def submit_create_modal(self):
        """
        생성 모달에서 '생성' 버튼 클릭
        """
        self.wait.until(
            EC.element_to_be_clickable(locator.MODAL_CREATE_BTN)
        ).click()

    # ======================================================
    # NET-IP-02 / 03 조회 & 상세
    # ======================================================

    def get_created_public_ip(self, timeout=30):
        """
        생성 완료된 공인 IP 카드에서 IP 주소 추출
        - 삭제 버튼이 활성화된 카드 기준
        """

        # 1️⃣ 생성 완료된 카드(삭제 버튼 기준)까지 대기
        self.wait.until(
            EC.element_to_be_clickable(locator.DELETE_BTN)
        )

        # 2️⃣ 그 시점에서 다시 h5 수집
        headers = self.driver.find_elements(*locator.PUBLIC_IP_TEXT)

        for h in headers:
            text = h.text.strip()
            if text.startswith("공인 IP"):
                match = re.search(r"(\d+\.\d+\.\d+\.\d+)", text)
                if match:
                    return match.group(1)

        assert False, "공인 IP 카드 생성 후 IP 텍스트를 찾지 못함"


    # ======================================================
    # NET-IP-04 삭제
    # ======================================================

    def delete_public_ip(self):
        """
        공인 IP 삭제 + 확인
        """
        self.wait.until(
            EC.element_to_be_clickable(locator.DELETE_BTN)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(locator.CONFIRM_DELETE_BTN)
        ).click()
