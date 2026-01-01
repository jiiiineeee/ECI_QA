import pytest
from pages.base_page import BasePage
from pages.login_page import LoginPage
from selenium.webdriver.common.by import By
import platform
from selenium.webdriver.common.keys import Keys

from tests.test_block_storage.conftest import go_to_last_page, edit_name, wait_for_invisibility_with_refresh
from utils.utils import wait_until_block_storage_available

class TestSnapshotSchedulerE2E():
    def test_create_snapshot_scheduler(self, browser_open, api_client, block_storage_for_delete):
        cmd_key = Keys.COMMAND if platform.system() == "Darwin" else Keys.CONTROL

        page = BasePage(browser_open)
        wait_until_block_storage_available(api_client, block_storage_for_delete, timeout=30)
        page.wait_clickable((By.XPATH, "(//div[@role='button'][.//span[contains(text(), '블록 스토리지')]])[1]"), timeout=10).click()
        page.wait_clickable((By.XPATH, "(//div[@role='button'][.//span[contains(text(), '스냅샷 스케줄러')]])"), timeout=10).click()

        page.wait_clickable((By.XPATH, "//button[text()='스케줄러 생성']"), timeout=10).click()

        name = page.wait_visibility_element((By.NAME, "name"), timeout=10)
        name.send_keys(cmd_key + "a")
        name.send_keys(Keys.BACKSPACE)
        name.send_keys("snapshot-scheduler-t1")

        page.wait_clickable((By.CSS_SELECTOR, "input[placeholder='블록 스토리지를 선택하세요']"), timeout=10).click()
        page.wait_clickable((By.XPATH, "//li[contains(@class, 'MuiAutocomplete-option') and contains(., 'disk-t1')]"), timeout=10).click()
        page.wait_clickable((By.XPATH, "//button[text()='생성']"), timeout=10).click()

        assert page.wait_clickable((By.XPATH, "//td[text()='snapshot-scheduler-t1']"), timeout=10), "스냅샷 스케줄러 생성 실패"

    def test_edit_snapshot(self, browser_open):
        page = BasePage(browser_open)

        page.wait_clickable((By.XPATH, "//td[text()='snapshot-scheduler-t1']"), timeout=10).click()
        edit_name(browser_open, "snapshot-scheduler-t1-1")
        go_to_last_page(browser_open)

        assert page.wait_visibility_element((By.XPATH, "//h5[contains(text(), 'snapshot-scheduler-t1-1')]"), timeout=10), "스냅샷 스케줄러 수정 실패"

    def test_delete_snapshot(self, browser_open, api_client, block_storage_for_delete):
        page = BasePage(browser_open)

        #page.wait_clickable((By.XPATH, "//td[text()='snapshot-t1-1']"), timeout=10).click()
        page.wait_clickable((By.XPATH, "//button[text()='삭제']"), timeout=10).click()
        page.wait_clickable((By.XPATH, "//button[contains(@class, 'MuiButton-containedError') and text()='삭제']"), timeout=10).click()

        assert wait_for_invisibility_with_refresh(browser_open, (By.XPATH, "//td[text()='snapshot-scheduler-t1-1']"), timeout=10, interval=2), "스냅샷 스케줄러 삭제 실패"

        storage_endpoint = f"{api_client.BASE_URL}/storage/block_storage/"f"{block_storage_for_delete}"
        api_client.delete(storage_endpoint)