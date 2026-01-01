import pytest
from utils.utils import wait_until_block_storage_available, wait_until_snapshot_deleted

from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import platform
from selenium.webdriver.common.keys import Keys
import time
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.common.exceptions import ElementClickInterceptedException

cmd_key = Keys.COMMAND if platform.system() == "Darwin" else Keys.CONTROL

@pytest.fixture
def block_storage(api_client): #블록 스토리지 생성 후 id 반환
    payload = {
        "name": "disk-t1",
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "size_gib": 10,
        "dr": False,
        "image_id": None,
        "snapshot_id": None
    }
    response = api_client.post(f"{api_client.BASE_URL}/storage/block_storage",
    json=payload)        
    response.raise_for_status()
    storage_id = response.json()["id"]

    yield storage_id
      
    api_client.delete( # 종료할 때 생성한 블록 스토리지 delete
        f"{api_client.BASE_URL}/storage/block_storage/{storage_id}"
    )
       
@pytest.fixture 
def block_storage_for_delete(api_client): # 삭제된거 다시 delete하면 오류가 발생할 수 있어서 삭제 전용으로 생성
    payload = {
        "name": "disk-t1",
        "zone_id": "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "size_gib": 10,
        "dr": False,            
        "image_id": None,
        "snapshot_id": None
    }        
    response = api_client.post(f"{api_client.BASE_URL}/storage/block_storage",
    json=payload)
    response.raise_for_status()
    storage_id = response.json()["id"]
    

    yield storage_id



@pytest.fixture
def snapshot(api_client, block_storage):
    wait_until_block_storage_available(api_client, block_storage, timeout=30)

    payload = {
        "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "name": "snapshot-t1",
        "block_storage_id": block_storage
    }

    response = api_client.post(f"{api_client.BASE_URL}/storage/block_storage/snapshot", json=payload)
    response.raise_for_status()
    snapshot_id = response.json()["id"]
        

    yield snapshot_id

    api_client.delete(
        f"{api_client.BASE_URL}/storage/block_storage/snapshot/{snapshot_id}"
    )
    wait_until_snapshot_deleted(api_client, snapshot_id, timeout=30) # 스냅샷 삭제 완료 대기 이후 block_storage에서 블록 스토리지 삭제

@pytest.fixture
def snapshot_scheduler(api_client, block_storage):
    wait_until_block_storage_available(api_client, block_storage, timeout=30)

    payload = {
        "zone_id":"0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0",
        "name": "snapshot-scheduler-t1",
        "block_storage_id": block_storage,
        "cron_expression":"2 4 * * *",
        "max_snapshots":7
    }

    response = api_client.post(f"{api_client.BASE_URL}/storage/block_storage/snapshot_scheduler", json=payload)
    response.raise_for_status()
    snapshot_scheduler_id = response.json()["id"]

    yield snapshot_scheduler_id
        
    api_client.delete(
        f"{api_client.BASE_URL}/storage/block_storage/snapshot_scheduler/{snapshot_scheduler_id}"
    )

@pytest.fixture
def block_storage_e2e(browser_open):
    cmd_key = Keys.COMMAND if platform.system() == "Darwin" else Keys.CONTROL
    name = "disk-t1"
    page = BasePage(browser_open)

    page.wait_clickable((By.XPATH, "(//div[@role='button'][.//span[contains(text(), '블록 스토리지')]])[1]"), timeout=10).click()
    page.wait_clickable((By.XPATH, "(//div[@role='button'][.//span[contains(text(), '블록 스토리지')]])[2]"), timeout=10).click()

    page.wait_clickable((By.XPATH, "//button[text()='블록 스토리지 생성']"), timeout=10).click()
    
    name_input = page.wait_visibility_element((By.NAME, "name"), timeout=10)
    name_input.send_keys(cmd_key + "a")
    name_input.send_keys(Keys.BACKSPACE)
    name_input.send_keys(name)
    page.wait_clickable((By.XPATH, "//button[text()='생성']"), timeout=10).click()

    page.wait_clickable((By.XPATH, "//td[text()='disk-t1']"), timeout=10).click()
    assert page.wait_visibility_element((By.XPATH, "//span[text()='준비됨']"), timeout=10), "블록 스토리지 생성 실패"

    yield name

def goto_block_storage_page(browser_open):
    page = BasePage(browser_open)
    
    page.wait_clickable((By.XPATH, "(//div[@role='button'][.//span[contains(text(), '블록 스토리지')]])[2]"), timeout=10).click()

def goto_snapshot_page(browser_open):
    page = BasePage(browser_open)
    
    page.wait_clickable((By.XPATH, "(//div[@role='button'][.//span[contains(text(), '스냅샷')]])"), timeout=10).click()

def goto_snapshot_scheduler_page(browser_open):
    page = BasePage(browser_open)
    page.wait_clickable((By.XPATH, "(//div[@role='button'][.//span[contains(text(), '블록 스토리지')]])[1]"), timeout=10).click()
    page.wait_clickable((By.XPATH, "(//div[@role='button'][.//span[contains(text(), '스냅샷 스케줄러')]])"), timeout=10).click()

def wait_for_invisibility_with_refresh(driver, locator, timeout=10, interval=2):
    start_time = time.time()
    
    while time.time() - start_time < timeout:
        try:
            # 요소가 있는지 확인
            element = driver.find_element(*locator)
            if not element.is_displayed():
                return True # 요소가 있지만 숨겨진 상태면 성공
        except NoSuchElementException:
            return True # 요소가 아예 없으면 삭제 완료로 간주
            
        # 아직 요소가 남아있다면 새로고침 후 대기
        driver.refresh()
        time.sleep(interval) 
        
    raise TimeoutException(f"{timeout}초 내에 요소가 사라지지 않았습니다.")

def go_to_last_page(driver):
    while True:
        try:
            # 1. '다음 페이지' 버튼 찾기 (보여주신 aria-label 활용)
            next_button = driver.find_element(By.XPATH, "//button[@aria-label='Go to next page']")
            
            # 2. 버튼이 비활성화(disabled) 상태인지 체크
            # MUI는 마지막 페이지에서 disabled 속성이 추가됩니다.
            if not next_button.is_enabled():
                print("마지막 페이지 도착: '다음' 버튼이 비활성화 상태입니다.")
                break
            
            # 3. 다음 페이지 클릭
            next_button.click()
            print("다음 페이지로 이동 중...")
            
            # 4. 페이지 전환 대기 (데이터 로딩 시간 고려)
            time.sleep(1.5) 
            
        except NoSuchElementException:
            print("다음 페이지 버튼을 찾을 수 없습니다. (페이지네이션이 없거나 이미 마지막)")
            break
        except ElementClickInterceptedException:
            # 로딩 인디케이터 등이 클릭을 방해할 경우 잠시 대기
            time.sleep(1)
            continue

def create_blockstorage(page, new_name):
    name = page.wait_visibility_element((By.NAME, "name"), timeout=10)
    name.send_keys(cmd_key + "a")
    name.send_keys(Keys.BACKSPACE)
    name.send_keys(new_name)
    page.wait_clickable((By.XPATH, "//button[text()='생성']"), timeout=10).click()

def edit_name(page, new_name):
    name = page.wait_visibility_element((By.NAME, "name"), timeout=10)
    name.send_keys(cmd_key + "a")
    name.send_keys(Keys.BACKSPACE)
    page.wait_clickable((By.XPATH, "//button[text()='수정']"), timeout=10).click()
    name.send_keys(new_name)
    page.wait_clickable((By.XPATH, "//button[text()='저장']"), timeout=10).click()

def delete_block_storage(page):
    page.wait_clickable((By.XPATH, "//td[text()='disk-t1-1']"), timeout=10).click()
    page.wait_clickable((By.XPATH, "//button[text()='삭제']"), timeout=10).click()
    page.wait_clickable((By.XPATH, "//button[contains(@class, 'MuiButton-containedError') and text()='삭제']"), timeout=10).click()