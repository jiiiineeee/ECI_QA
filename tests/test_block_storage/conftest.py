import pytest

from pages.block_storage_page import BlockStoragePage
from data.block_storage_payload import create_block_storage_payload, create_snapshot_payload, create_snapshot_scheduler_payload


@pytest.fixture
def block_storage(api_client): #블록 스토리지 생성 후 id 반환
    payload = create_block_storage_payload()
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
    payload = create_block_storage_payload()
    response = api_client.post(f"{api_client.BASE_URL}/storage/block_storage",
    json=payload)
    response.raise_for_status()
    storage_id = response.json()["id"]
    
    yield storage_id


@pytest.fixture
def snapshot(api_client, block_storage):
    BlockStoragePage.wait_until_block_storage_available(api_client, block_storage, timeout=30)

    payload = create_snapshot_payload(block_storage)

    response = api_client.post(f"{api_client.BASE_URL}/storage/block_storage/snapshot", json=payload)
    response.raise_for_status()
    snapshot_id = response.json()["id"]
        

    yield snapshot_id

    api_client.delete(
        f"{api_client.BASE_URL}/storage/block_storage/snapshot/{snapshot_id}"
    )
    BlockStoragePage.wait_until_snapshot_deleted(api_client, snapshot_id, timeout=30) # 스냅샷 삭제 완료 대기 이후 block_storage에서 블록 스토리지 삭제

@pytest.fixture
def snapshot_scheduler(api_client, block_storage):
    BlockStoragePage.wait_until_block_storage_available(api_client, block_storage, timeout=30)
    payload = create_snapshot_scheduler_payload(block_storage)
    
    response = api_client.post(f"{api_client.BASE_URL}/storage/block_storage/snapshot_scheduler", json=payload)
    response.raise_for_status()
    snapshot_scheduler_id = response.json()["id"]

    yield snapshot_scheduler_id
        
    api_client.delete(
        f"{api_client.BASE_URL}/storage/block_storage/snapshot_scheduler/{snapshot_scheduler_id}"
    )
'''
def wait_for_visibility_with_refresh(driver, locator, timeout=10, interval=2):
    start_time = time.time()
    
    while time.time() - start_time < timeout:
        try:
            # 요소가 있는지 확인
            element = driver.find_element(*locator)
            if element.is_displayed():
                return True # 요소가 보여지고 있으면 성공
        except NoSuchElementException:
            return True # 요소가 아예 없으면 삭제 완료로 간주
            
        driver.refresh()
        time.sleep(interval) 
        
    raise TimeoutException(f"{timeout}초 내에 요소가 사라지지 않았습니다.")

def wait_for_invisibility_with_refresh(driver, locator, timeout=10, interval=2):
    start_time = time.time()
    
    while time.time() - start_time < timeout:
        try:
            # 1. 일단 현재 화면에서 요소가 사라졌는지 아주 짧게(예: 1~2초) 확인
            WebDriverWait(driver, interval).until(EC.invisibility_of_element_located(locator))
            return True
        except TimeoutException:
            # 2. 지정된 interval 동안 안 사라졌다면 새로고침 실행
            print(f"요소가 아직 존재함. 새로고침 시도... (경과: {int(time.time() - start_time)}초)")
            driver.refresh()
            # 3. 새로고침 후 페이지가 안정화될 때까지 아주 잠시 대기
            time.sleep(1) 
            
    raise TimeoutException(f"{timeout}초 동안 {locator} 요소가 사라지지 않았습니다.")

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
    name = page.wait_visibility_element(locator.BS_NAME_INPUT, timeout=10)
    name.send_keys(cmd_key + "a")
    name.send_keys(Keys.BACKSPACE)
    name.send_keys(new_name)
    page.wait_clickable(locator.BS_SUBMIT_BTN, timeout=10).click()

def edit_name(page, new_name):
    page.wait_clickable(locator.BS_EDIT_BTN, timeout=10).click()
    name = page.wait_visibility_element(locator.BS_NAME_INPUT, timeout=10)
    name.send_keys(cmd_key + "a")
    name.send_keys(Keys.BACKSPACE)
    name.send_keys(new_name)
    page.wait_clickable(locator.BS_SAVE_BTN, timeout=10).click()

def delete_block_storage(page):
    page.wait_clickable(locator.BS_DELETE_BTN, timeout=10).click()
    page.wait_clickable(locator.BS_DELETE_CONFIRM_BTN, timeout=10).click()
def goto_page_by_name(page, name):
    page.wait_clickable((By.XPATH, f"//td[text()='{name}']"), timeout=10).click()
'''