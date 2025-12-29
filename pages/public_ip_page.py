from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
import re


class PublicIPPage(BasePage):
    """
    공인 IP E2E Page Object
    - 생성
    - 상세 확인
    - 삭제
    """

    # ======================================================
    # locators
    # ======================================================

    # 공인 IP 생성 버튼 (아이콘 기준)
    CREATE_ICON = (
        By.CSS_SELECTOR,
        "[data-testid='plusIcon']"
    )

    # 생성 모달 - 생성 버튼
    MODAL_CREATE_BTN = (
        By.CSS_SELECTOR,
        "button[type='submit']"
    )

    # 공인 IP 표시 영역 (h5 + 텍스트)
    PUBLIC_IP_TEXT = (
        By.CSS_SELECTOR,
        "h5[class*='MuiTypography-h5']"
    )

    # 상세 화면 삭제 버튼
    DELETE_BTN = (
        By.CSS_SELECTOR,
        "button.MuiButton-outlinedError"
    )

    # 삭제 확인 버튼
    CONFIRM_DELETE_BTN = (
        By.CSS_SELECTOR,
        ".MuiDialogActions-root button.MuiButton-containedError"
    )

    # ======================================================
    # actions
    # ======================================================

    def wait_page_loaded(self):
        self.wait.until(
            EC.visibility_of_element_located(self.CREATE_ICON)
        )

    def click_create(self):
        icon = self.wait.until(
            EC.element_to_be_clickable(self.CREATE_ICON)
        )
        icon.find_element(By.XPATH, "./ancestor::button").click()

    def submit_create_modal(self):
        self.wait.until(
            EC.element_to_be_clickable(self.MODAL_CREATE_BTN)
        ).click()


    PUBLIC_IP_HEADER = (By.CSS_SELECTOR, "h5")

    def get_created_public_ip(self):
        """
        생성된 공인 IP 카드의 IP 주소 반환
        """
        self.wait.until(
            EC.presence_of_element_located(self.PUBLIC_IP_HEADER)
        )

        headers = self.driver.find_elements(*self.PUBLIC_IP_HEADER)

        for h in headers:
            text = h.text.strip()
            if text.startswith("공인 IP:"):
                match = re.search(r"(\d+\.\d+\.\d+\.\d+)", text)
                assert match, f"IP 파싱 실패: {text}"
                return match.group(1)

        assert False, "생성된 공인 IP 텍스트를 찾지 못함"

    def delete_public_ip(self):
        self.wait.until(
            EC.element_to_be_clickable(self.DELETE_BTN)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(self.CONFIRM_DELETE_BTN)
        ).click()
