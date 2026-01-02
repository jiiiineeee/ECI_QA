import pytest
from pages.base_page import BasePage
from pages.login_page import LoginPage
from selenium.webdriver.common.by import By
import platform
from selenium.webdriver.common.keys import Keys
from utils import locator

from tests.test_block_storage.conftest import go_to_last_page, edit_name, wait_for_invisibility_with_refresh
from utils.utils import wait_until_block_storage_available

class TestSnapshotSchedulerE2E():
    def test_create_snapshot_scheduler(self, browser_open, api_client, block_storage):
        cmd_key = Keys.COMMAND if platform.system() == "Darwin" else Keys.CONTROL

        page = BasePage(browser_open)
        wait_until_block_storage_available(api_client, block_storage, timeout=30)
        page.wait_clickable(locator.BS_ROLE_BTN, timeout=10).click()
        page.wait_clickable(locator.SS_SCHEDULER_PAGE_BTN, timeout=10).click()

        page.wait_clickable(locator.SNAPSHOT_SCHEDULER_CREATE_BTN, timeout=10).click()

        name = page.wait_visibility_element(locator.BS_NAME_INPUT, timeout=10)
        name.send_keys(cmd_key + "a")
        name.send_keys(Keys.BACKSPACE)
        name.send_keys("snapshot-scheduler-t1")

        page.wait_clickable(locator.SNAPSHOT_SEL_BS, timeout=10).click()
        page.wait_clickable(locator.SNAPSHOT_SEL_BS_T1, timeout=10).click()
        page.wait_clickable(locator.BS_SUBMIT_BTN, timeout=10).click()

        assert page.wait_visibility_element(locator.SNAPSHOT_SCHEDULER_T1, timeout=10), "스냅샷 스케줄러 생성 실패"

    def test_edit_snapshot(self, browser_open, api_client, snapshot_scheduler):
        page = BasePage(browser_open)

        page.wait_clickable(locator.SS_SCHEDULER_PAGE_BTN, timeout=10).click()
        go_to_last_page(browser_open)
        page.wait_clickable(locator.SNAPSHOT_SCHEDULER_T1, timeout=10).click()
        edit_name(page, "snapshot-scheduler-t1-1")
        go_to_last_page(browser_open)

        assert page.wait_visibility_element(locator.SNAPSHOT_SCHEDULER_T1_1, timeout=10), "스냅샷 스케줄러 수정 실패"

    def test_delete_snapshot(self, browser_open, api_client, snapshot_scheduler):
        page = BasePage(browser_open)

        page.wait_clickable(locator.SS_SCHEDULER_PAGE_BTN, timeout=10).click()
        go_to_last_page(browser_open)
        
        delete_block_storage(page)

        assert wait_invisibility_element(locator.SNAPSHOT_SCHEDULER_T1, timeout=10), "스냅샷 스케줄러 삭제 실패"