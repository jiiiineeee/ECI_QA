import pytest
from pages.block_storage_page import BlockStoragePage
from selenium.webdriver.common.by import By
import platform
from selenium.webdriver.common.keys import Keys
from utils import locator
import time


class TestSnapshotE2E():
    
    def test_create_snapshot(self, browser_open, api_client, block_storage):
        cmd_key = Keys.COMMAND if platform.system() == "Darwin" else Keys.CONTROL

        page = BlockStoragePage(browser_open)
        BlockStoragePage.wait_until_block_storage_available(api_client, block_storage, timeout=30)

        page.wait_clickable(locator.BS_ROLE_BTN, timeout=10).click()
        page.wait_clickable(locator.SS_PAGE_BTN, timeout=10).click()
        page.wait_clickable(locator.SNAPSHOT_CREATE_BTN, timeout=10).click()

        BlockStoragePage.create_blockstorage(page, "snapshot-t1")

        page.wait_clickable(locator.SNAPSHOT_SEL_BS, timeout=10).click()
        page.wait_clickable(locator.SNAPSHOT_SEL_BS_T1, timeout=10).click()
        page.wait_clickable(locator.BS_SUBMIT_BTN, timeout=10).click()

        BlockStoragePage.go_to_last_page(browser_open)

        assert page.wait_clickable(locator.SNAPSHOT_T1, timeout=10), "스냅샷 생성 실패"

        page.wait_clickable(locator.SNAPSHOT_T1, timeout=10).click()
        BlockStoragePage.delete_block_storage(page)
        time.sleep(10)

    def test_edit_snapshot(self, browser_open, api_client, snapshot):
        page = BlockStoragePage(browser_open)

        page.driver.refresh()
        page.wait_clickable(locator.SS_PAGE_BTN, timeout=10).click()
        BlockStoragePage.go_to_last_page(browser_open)

        page.wait_clickable(locator.SNAPSHOT_T1, timeout=10).click()
        BlockStoragePage.edit_name(page, "snapshot-t1-1")

        BlockStoragePage.go_to_last_page(browser_open)

        assert page.wait_visibility_element((By.XPATH, "//h5[text()='snapshot-t1-1']"), timeout=10), "스냅샷 수정 실패"

    def test_delete_snapshot(self, browser_open, api_client, snapshot):
        page = BlockStoragePage(browser_open)

        page.wait_clickable(locator.SS_PAGE_BTN, timeout=10).click()
        BlockStoragePage.go_to_last_page(browser_open)

        page.wait_clickable(locator.SNAPSHOT_T1, timeout=10).click()
        BlockStoragePage.delete_block_storage(page)
        assert page.wait_invisibility_element(locator.SNAPSHOT_T1, timeout=10), "스냅샷 삭제 실패"
    
    def test_get_snapshot(self, browser_open, api_client, snapshot):
        page = BlockStoragePage(browser_open)

        storage_endpoint = f"{api_client.BASE_URL}/storage/block_storage/snapshot/{snapshot}"
        response = api_client.get(storage_endpoint)
        print("Get Block Storage Response:", response.json())

        page.driver.refresh()
        time.sleep(2)
        BlockStoragePage.go_to_last_page(browser_open)
        page.wait_clickable(locator.SNAPSHOT_T1, timeout=10).click()
        details = BlockStoragePage.get_detail_info_snapshot(browser_open)
        print("Snapshot Details from UI:", details)

        assert details.get("ID") == response.json().get('id'), "스냅샷 ID 불일치"
        assert details.get("이름") == response.json().get('name'), "스냅샷 이름 불일치"

