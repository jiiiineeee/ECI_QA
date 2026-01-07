import pytest
from pages.block_storage_page import BlockStoragePage
from selenium.webdriver.common.by import By
import platform
from selenium.webdriver.common.keys import Keys
from utils import locator
import time

cmd_key = Keys.COMMAND if platform.system() == "Darwin" else Keys.CONTROL

class TestBlockStorageE2E:

    def test_create_block_storage(self, browser_open):
        page = BlockStoragePage(browser_open)
        page.wait_clickable(locator.BS_ROLE_BTN, timeout=10).click()
        page.wait_clickable(locator.BS_PAGE_BTN, timeout=10).click()

        BlockStoragePage.wait_for_invisibility_with_refresh(browser_open, locator.DISK_T1, timeout=30, interval=2)

        page.wait_clickable(locator.BS_CREATE_BTN, timeout=10).click()
        BlockStoragePage.create_blockstorage(page, "disk-t1")
        page.wait_clickable(locator.BS_SUBMIT_BTN, timeout=10).click()
        BlockStoragePage.refresh_and_wait(browser_open)

        BlockStoragePage.go_to_last_page(browser_open)
        assert page.wait_clickable(locator.DISK_T1, timeout=10), "블록 스토리지 생성 실패"

        page.wait_clickable(locator.DISK_T1, timeout=10).click()
        BlockStoragePage.delete_block_storage(page)
        BlockStoragePage.refresh_and_wait(browser_open)
        BlockStoragePage.wait_for_invisibility_with_refresh(browser_open, locator.DISK_T1, timeout=30, interval=2)


    def test_edit_block_storage(self, browser_open, block_storage):
        page = BlockStoragePage(browser_open)

        BlockStoragePage.refresh_and_wait(browser_open)

        BlockStoragePage.go_to_last_page(browser_open)
        page.wait_clickable(locator.DISK_T1, timeout=10).click()
        BlockStoragePage.edit_name(page, "disk-t1-1")
        page.wait_clickable(locator.BS_EDIT_BTN, timeout=10).click()
        page.wait_clickable(locator.BS_PAGE_BTN, timeout=10).click()

        BlockStoragePage.go_to_last_page(browser_open)

        assert page.wait_clickable(locator.DISK_T1_1, timeout=10), "블록 스토리지 수정 실패"

    def test_delete_block_storage(self, browser_open, block_storage):
        page = BlockStoragePage(browser_open)

        BlockStoragePage.go_to_last_page(browser_open)

        page.wait_clickable(locator.DISK_T1, timeout=10).click()
        BlockStoragePage.delete_block_storage(page)
        BlockStoragePage.refresh_and_wait(browser_open)

        assert BlockStoragePage.wait_for_invisibility_with_refresh(browser_open, locator.DISK_T1, timeout=30, interval=2), "블록 스토리지 삭제 실패"

    def test_get_block_storage(self, browser_open, api_client, block_storage):
        page = BlockStoragePage(browser_open)

        storage_endpoint = f"{api_client.BASE_URL}/storage/block_storage/"f"{block_storage}"
        response = api_client.get(storage_endpoint)

        BlockStoragePage.go_to_last_page(browser_open)
        page.wait_clickable(locator.DISK_T1, timeout=10).click()
        get_detail = BlockStoragePage.get_detail_info(browser_open)

        assert get_detail['ID'] == response.json().get('id'), "블록 스토리지 ID 불일치"


    def test_create_snapshot_in_bs(self, api_client, browser_open, block_storage):
        page = BlockStoragePage(browser_open)
        BlockStoragePage.wait_until_block_storage_available(api_client, block_storage, timeout=30)

        page.wait_clickable(locator.BS_PAGE_BTN, timeout=10).click()
        BlockStoragePage.go_to_last_page(browser_open)

        page.wait_clickable(locator.DISK_T1, timeout=10).click()
        page.wait_clickable(locator.SNAPSHOT_CREATE_BTN, timeout=10).click()
        BlockStoragePage.edit_snapshot_name(page, "snapshot-t1")
        page.wait_clickable(locator.BS_SS_SUBMIT_BTN, timeout=10).click()
        BlockStoragePage.refresh_and_wait(browser_open)
        page.wait_clickable(locator.SS_PAGE_BTN, timeout=10).click()

        BlockStoragePage.go_to_last_page(browser_open)

        assert page.wait_clickable(locator.SNAPSHOT_T1, timeout=10), "스냅샷 생성 실패"

        page.wait_clickable(locator.SNAPSHOT_T1, timeout=10).click()
        BlockStoragePage.delete_block_storage(page)
        BlockStoragePage.wait_for_invisibility_with_refresh(browser_open, locator.SNAPSHOT_T1, timeout=30, interval=2)

        page.wait_clickable(locator.BS_PAGE_BTN, timeout=10).click()

        BlockStoragePage.go_to_last_page(browser_open)
        page.wait_clickable(locator.DISK_T1, timeout=10).click()
        BlockStoragePage.delete_block_storage(page)