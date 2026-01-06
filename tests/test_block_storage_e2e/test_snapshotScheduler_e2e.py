import pytest
from pages.block_storage_page import BlockStoragePage
import platform
from selenium.webdriver.common.keys import Keys
from utils import locator
import time

from pages.block_storage_page import BlockStoragePage

class TestSnapshotSchedulerE2E():
    def test_create_snapshot_scheduler(self, browser_open, api_client, block_storage):
        cmd_key = Keys.COMMAND if platform.system() == "Darwin" else Keys.CONTROL

        page = BlockStoragePage(browser_open)
        BlockStoragePage.wait_until_block_storage_available(api_client, block_storage, timeout=30)

        page.wait_clickable(locator.BS_ROLE_BTN, timeout=10).click()
        page.wait_clickable(locator.SS_SCHEDULER_PAGE_BTN, timeout=10).click()
        page.wait_clickable(locator.BS_CREATE_BTN, timeout=10).click()

        name = page.wait_visibility_element(locator.BS_NAME_INPUT, timeout=10)
        name.send_keys(cmd_key + "a")
        name.send_keys(Keys.BACKSPACE)
        name.send_keys("snapshot-scheduler-t1")

        page.wait_clickable(locator.SNAPSHOT_SEL_BS, timeout=10).click()
        page.wait_clickable(locator.SNAPSHOT_SEL_BS_T1, timeout=10).click()
        page.wait_clickable(locator.BS_SUBMIT_BTN, timeout=10).click()

        assert page.wait_visibility_element(locator.SNAPSHOT_SCHEDULER_T1, timeout=10), "스냅샷 스케줄러 생성 실패"

        page.wait_clickable(locator.SNAPSHOT_SCHEDULER_T1, timeout=10).click()
        BlockStoragePage.delete_block_storage(page)

    def test_edit_snapshot_scheduler(self, browser_open, api_client, snapshot_scheduler):
        page = BlockStoragePage(browser_open)

        page.driver.refresh()
        page.wait_clickable(locator.SS_SCHEDULER_PAGE_BTN, timeout=10).click()
        BlockStoragePage.go_to_last_page(browser_open)

        page.wait_clickable(locator.SNAPSHOT_SCHEDULER_T1, timeout=10).click()
        BlockStoragePage.edit_name(page, "snapshot-scheduler-t1-1")

        page.wait_clickable(locator.SS_SCHEDULER_PAGE_BTN, timeout=10).click()
        BlockStoragePage.go_to_last_page(browser_open)

        assert page.wait_visibility_element(locator.SNAPSHOT_SCHEDULER_T1_1, timeout=10), "스냅샷 스케줄러 수정 실패"

    def test_delete_snapshot_scheduler(self, browser_open, api_client, snapshot_scheduler):
        page = BlockStoragePage(browser_open)

        page.driver.refresh()
        page.wait_clickable(locator.SS_SCHEDULER_PAGE_BTN, timeout=10).click()
        BlockStoragePage.go_to_last_page(browser_open)

        page.wait_clickable(locator.SNAPSHOT_SCHEDULER_T1, timeout=10).click()
        BlockStoragePage.delete_block_storage(page)

        assert page.wait_invisibility_element(locator.SNAPSHOT_SCHEDULER_T1, timeout=10), "스냅샷 스케줄러 삭제 실패"

    def test_get_snapshot_scheduler(self, browser_open, api_client, snapshot_scheduler):
        page = BlockStoragePage(browser_open)

        storage_endpoint = f"{api_client.BASE_URL}/storage/block_storage/snapshot_scheduler/{snapshot_scheduler}"
        response = api_client.get(storage_endpoint)
        print("Get Block Storage Response:", response.json())

        page.wait_clickable(locator.BS_ROLE_BTN, timeout=10).click()
        page.wait_clickable(locator.SS_SCHEDULER_PAGE_BTN, timeout=10).click()
        
        page.driver.refresh()
        time.sleep(2)
        BlockStoragePage.go_to_last_page(browser_open)
        page.wait_clickable(locator.SNAPSHOT_SCHEDULER_T1, timeout=10).click()
        details = BlockStoragePage.get_detail_info_snapshot(browser_open)
        print("Snapshot Details from UI:", details)

        assert details.get("ID") == response.json().get('id'), "스냅샷 ID 불일치"