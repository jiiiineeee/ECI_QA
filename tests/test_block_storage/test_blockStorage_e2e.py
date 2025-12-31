import pytest
from pages.base_page import BasePage
from pages.login_page import LoginPage
from selenium.webdriver.common.by import By
import platform
from selenium.webdriver.common.keys import Keys

from tests.test_block_storage.conftest import create_blockstorage, goto_block_storage_page, goto_snapshot_page, wait_for_invisibility_with_refresh, go_to_last_page, edit_name

cmd_key = Keys.COMMAND if platform.system() == "Darwin" else Keys.CONTROL

class TestBlockStorageE2E:
    def test_create_block_storage(self, browser_open):
        page = BasePage(browser_open)
        page.wait_clickable((By.XPATH, "(//div[@role='button'][.//span[contains(text(), '블록 스토리지')]])[1]"), timeout=10).click()
        goto_block_storage_page(browser_open)

        page.wait_clickable((By.XPATH, "//button[text()='블록 스토리지 생성']"), timeout=10).click()
        create_blockstorage(page, "disk-t1")

        go_to_last_page(browser_open)
        assert page.wait_clickable((By.XPATH, "//td[text()='disk-t1']"), timeout=10), "블록 스토리지 생성 실패"

    def test_edit_block_storage(self, browser_open):
        page = BasePage(browser_open)

        goto_block_storage_page(browser_open)
        go_to_last_page(browser_open)
        page.wait_clickable((By.XPATH, "//td[text()='disk-t1']"), timeout=10).click()
        edit_name(browser_open, "disk-t1-1")

        assert page.wait_visibility_element((By.XPATH, "//h5[contains(text(), 'disk-t1-1')]"), timeout=10), "블록 스토리지 수정 실패"

    def test_delete_block_storage(self, browser_open):
        page = BasePage(browser_open)

        goto_block_storage_page(browser_open)
        go_to_last_page(browser_open)

        page.wait_clickable((By.XPATH, "//td[text()='disk-t1-1']"), timeout=10).click()
        page.wait_clickable((By.XPATH, "//button[text()='삭제']"), timeout=10).click()
        page.wait_clickable((By.XPATH, "//button[contains(@class, 'MuiButton-containedError') and text()='삭제']"), timeout=10).click()

        assert wait_for_invisibility_with_refresh(browser_open, (By.XPATH, "//td[text()='disk-t1-1']"), timeout=10, interval=2), "블록 스토리지 삭제 실패"

    def test_create_snapshot_in_bs(self, browser_open):
        page = BasePage(browser_open)

        goto_block_storage_page(browser_open)
        page.wait_clickable((By.XPATH, "//button[text()='블록 스토리지 생성']"), timeout=10).click()
        create_blockstorage(page, "disk-t1")

        goto_block_storage_page(browser_open)
        go_to_last_page(browser_open)
        page.wait_clickable((By.XPATH, "//td[text()='disk-t1-1']"), timeout=10).click()
        page.wait_visibility_element((By.XPATH, "//span[contains(text(), '준비됨')]"), timeout=10)
        page.wait_clickable((By.XPATH, "//button[text()='스냅샷 생성']"), timeout=10).click()
        name = page.wait_visibility_element((By.XPATH, "//input[starts-with(@value, 'snapshot-')]"), timeout=10)
        name.send_keys(cmd_key + "a")
        name.send_keys(Keys.BACKSPACE)
        name.send_keys("snapshot-t1")
        page.wait_clickable((By.XPATH, "//button[text()='생성']"), timeout=10).click()

        goto_snapshot_page(browser_open)
        assert page.wait_clickable((By.XPATH, "//td[contains(text(), 'snapshot-t1')]"), timeout=10), "스냅샷 생성 실패"
    