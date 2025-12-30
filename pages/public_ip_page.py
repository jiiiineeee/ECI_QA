from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage
from utils import locator


class PublicIPPage(BasePage):

    def wait_page_loaded(self):
        self.wait.until(
            EC.visibility_of_element_located(locator.CREATE_ICON)
        )

    def click_create(self):
        icon = self.wait.until(
            EC.element_to_be_clickable(locator.CREATE_ICON)
        )
        icon.find_element(By.XPATH, "./ancestor::button").click()

    def submit_create_modal(self):
        # zoneId hidden input 렌더링 보장
        self.wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "input[name='zoneId']")
            )
        )
        self.wait.until(
            EC.element_to_be_clickable(locator.MODAL_CREATE_BTN)
        ).click()

    def wait_public_ip_created(self, timeout=30):
        """
        IP 문자열이 아니라 '카드 생성' 기준으로 성공 판단
        """
        WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "div.MuiPaper-root")
            ),
            "공인 IP 카드가 생성되지 않음"
        )

    def delete_public_ip(self):
        self.wait.until(
            EC.element_to_be_clickable(locator.DELETE_BTN)
        ).click()

        self.wait.until(
            EC.element_to_be_clickable(locator.CONFIRM_DELETE_BTN)
        ).click()
