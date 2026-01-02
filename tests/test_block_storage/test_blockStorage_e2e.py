import pytest
from pages.base_page import BasePage
from pages.login_page import LoginPage
from selenium.webdriver.common.by import By
import platform
from selenium.webdriver.common.keys import Keys
from utils import locator
import time

from tests.test_block_storage.conftest import create_blockstorage, delete_block_storage,wait_for_invisibility_with_refresh, go_to_last_page, edit_name

cmd_key = Keys.COMMAND if platform.system() == "Darwin" else Keys.CONTROL

class TestBlockStorageE2E:
    def test_create_block_storage(self, browser_open):
        page = BasePage(browser_open)
        page.wait_clickable(locator.BS_ROLE_BTN, timeout=10).click()
        page.wait_clickable(locator.BS_PAGE_BTN, timeout=10).click()

        page.wait_clickable(locator.BS_CREATE_BTN, timeout=10).click()
        create_blockstorage(page, "disk-t1")

        go_to_last_page(browser_open)
        assert page.wait_clickable(locator.DISK_T1, timeout=10), "블록 스토리지 생성 실패"

    def test_edit_block_storage(self, browser_open):
        page = BasePage(browser_open)

        page.wait_clickable(locator.BS_CREATE_BTN, timeout=10).click()
        create_blockstorage(page, "disk-t1")

        go_to_last_page(browser_open)
        page.wait_clickable(locator.DISK_T1, timeout=10).click()
        edit_name(page, "disk-t1-1")
        page.wait_clickable(locator.BS_EDIT_BTN, timeout=10).click()
        page.wait_clickable(locator.BS_PAGE_BTN, timeout=10).click()

        assert page.wait_clickable(locator.DISK_T1_1, timeout=10), "블록 스토리지 수정 실패"
        '''
        page.wait_clickable(locator.BS_PAGE_BTN, timeout=10).click()
        go_to_last_page(browser_open)
        page.wait_clickable(locator.DISK_T1_1, timeout=10).click()
        delete_block_storage(page)
        '''

    def test_delete_block_storage(self, browser_open):
        page = BasePage(browser_open)

        page.wait_clickable(locator.BS_PAGE_BTN, timeout=10).click()
        go_to_last_page(browser_open)

        page.wait_clickable(locator.DISK_T1, timeout=10).click()
        delete_block_storage(page)

        assert wait_for_invisibility_with_refresh(browser_open, (By.XPATH, "//td[text()='disk-t1-1']"), timeout=10, interval=2), "블록 스토리지 삭제 실패"

    def test_create_snapshot_in_bs(self, browser_open):#생성까지 작동
        page = BasePage(browser_open)
        time.sleep(10)  # 블록 스토리지 준비 시간

        page.wait_clickable(locator.BS_PAGE_BTN, timeout=10).click()
        go_to_last_page(browser_open)
        page.wait_clickable(locator.DISK_T1_1, timeout=10).click()
        page.wait_clickable(locator.SNAPSHOT_CREATE_BTN, timeout=10).click()
        name = page.wait_visibility_element(locator.SNAPSHOT_NAME_INPUT, timeout=10)
        name.send_keys(cmd_key + "a")
        name.send_keys(Keys.BACKSPACE)
        name.send_keys("snapshot-t1")
        page.wait_clickable(locator.BS_SUBMIT_BTN, timeout=10).click()

        assert page.wait_clickable(locator.SNAPSHOT_T1_BS, timeout=10).click(), "스냅샷 생성 실패"

        delete_block_storage(page)
        page.wait_clickable(locator.SS_PAGE_BTN, timeout=10).click()
    