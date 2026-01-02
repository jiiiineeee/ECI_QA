import pytest
from pages.base_page import BasePage
from pages.login_page import LoginPage
from selenium.webdriver.common.by import By
import platform
from selenium.webdriver.common.keys import Keys
from utils import locator

from utils.utils import wait_until_block_storage_available
from tests.test_block_storage.conftest import go_to_last_page, wait_for_invisibility_with_refresh, edit_name, delete_block_storage

class TestSnapshotE2E():
    def test_create_snapshot(self, browser_open, api_client, block_storage_for_delete):
        cmd_key = Keys.COMMAND if platform.system() == "Darwin" else Keys.CONTROL

        page = BasePage(browser_open)
        wait_until_block_storage_available(api_client, block_storage_for_delete, timeout=30)

        page.wait_clickable(locator.BS_ROLE_BTN, timeout=10).click()
        page.wait_clickable(locator.SS_PAGE_BTN, timeout=10).click()
        page.wait_clickable(locator.SNAPSHOT_CREATE_BTN, timeout=10).click()

        name = page.wait_visibility_element((By.NAME, "name"), timeout=10)
        name.send_keys(cmd_key + "a")
        name.send_keys(Keys.BACKSPACE)
        name.send_keys("snapshot-t1")

        page.wait_clickable(locator.SNAPSHOT_SEL_BS, timeout=10).click()
        page.wait_clickable(locator.SNAPSHOT_SEL_BS_T1, timeout=10).click()
        page.wait_clickable(locator.BS_SUBMIT_BTN, timeout=10).click()

        page.wait_clickable(locator.SS_PAGE_BTN, timeout=10).click()
        assert page.wait_clickable(locator.SNAPSHOT_T1, timeout=10), "스냅샷 생성 실패"

    def test_edit_snapshot(self, browser_open, api_client, snapshot):
        page = BasePage(browser_open)

        page.wait_clickable(locator.SS_PAGE_BTN, timeout=10).click()
        go_to_last_page(browser_open)

        page.wait_clickable(locator.SNAPSHOT_T1, timeout=10).click()
        edit_name(page, "snapshot-t1-1")

        go_to_last_page(browser_open)

        assert page.wait_visibility_element((By.XPATH, "//h5[text()='snapshot-t1-1']"), timeout=10), "스냅샷 수정 실패"

    def test_delete_snapshot(self, browser_open, api_client, snapshot):
        page = BasePage(browser_open)

        page.wait_clickable(locator.SS_PAGE_BTN, timeout=10).click()
        go_to_last_page(browser_open)

        page.wait_clickable(locator.SNAPSHOT_T1, timeout=10).click()
        delete_block_storage(page)
        go_to_last_page(browser_open)
        assert page.wait_visibility_element(locator.STATUS_DELETING, timeout=10), "스냅샷 삭제 실패"


