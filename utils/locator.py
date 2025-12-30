from selenium.webdriver.common.by import By

# --- 로그인 및 프로필 ---
USERNAME_INPUT = (By.NAME, "loginId")
PASSWORD_INPUT = (By.NAME, "password")
LOGIN_BTN = (By.XPATH, "//button[text()='로그인']")
PROFILE_BTN = (By.CSS_SELECTOR, "button.MuiAvatar-root")

# --- 메뉴 관련 (CSS Selector 위주) ---
MENU_OPEN_BUTTON = (By.CSS_SELECTOR, 'button[aria-label="메뉴 열기"], [data-testid="barsIcon"]')
OBJECT_STORAGE_MENU = (By.XPATH, "//span[contains(@class, 'MuiListItemText-primary') and contains(text(), '오브젝트 스토리지')]")
DASHBOARD_SUB_MENU = (By.XPATH, "//span[contains(@class, 'MuiListItemText-primary') and text()='대시보드']")
BUCKET_MENU = (By.XPATH, "//span[contains(@class, 'MuiListItemText-primary') and text()='버킷']")
USER_MENU = (By.XPATH, "//span[contains(@class, 'MuiListItemText-primary') and text()='사용자']")

# --- 공통 버튼 (여러 곳에서 재사용) ---
# 빨간색 테두리 삭제 버튼 (버킷 상세, 사용자 상세 공통)
OUTLINED_DELETE_BTN = (By.CSS_SELECTOR, "button.MuiButton-outlinedError")
# 모달 내 빨간색 채워진 삭제 버튼 (최종 확인용)
CONFIRM_DELETE_BTN = (By.CSS_SELECTOR, "button.MuiButton-containedError")
# 일반 수정 및 저장 버튼
EDIT_BUTTON = (By.XPATH, "//button[text()='수정']")
SAVE_BUTTON = (By.XPATH, "//button[text()='저장']")

# --- 버킷 관련 ---
CREATE_BUCKET_OPEN_BUTTON = (By.XPATH, "//button[normalize-space()='버킷 생성']")
BUCKET_NAME_INPUT = (By.CSS_SELECTOR, "input[name='name']")
BUCKET_SUBMIT_BUTTON = (By.XPATH, "//button[text()='버킷 생성하기']")
BUCKET_DETAIL_TITLE = (By.CSS_SELECTOR, "h5.MuiTypography-h5")
# 버킷 수정 시 입력창 (모달 내부)
EDIT_NAME_INPUT = (By.CSS_SELECTOR, "div[role='dialog'] input[name='name']")

# --- 사용자 관련 ---
CREATE_USER_OPEN_BUTTON = (By.XPATH, "//button[contains(., '사용자 생성')]")
USER_NAME_INPUT = (By.CSS_SELECTOR, "input[name='name']")
USER_SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
# 사용자 삭제 버튼 (상세 페이지 내)
DELETE_USER_BTN = (By.XPATH, "//button[text()='사용자 삭제']")

# --- 권한(Grant) 및 삭제 관련 ---
GRANT_CREATE_OPEN_BUTTON = (By.XPATH, "//button[contains(., '권한 생성')]")
USER_SELECT_INPUT = (By.CSS_SELECTOR, "input.MuiAutocomplete-input")
GRANT_FINAL_SUBMIT_BUTTON = (By.XPATH, "//div[@role='dialog']//button[text()='생성']")

EDIT_PERMISSION_BTN = (By.CSS_SELECTOR, "button[aria-label='권한 수정']")
# 드롭다운 박스 (현재 선택된 텍스트가 무엇이든 선택 가능하도록 역할 기반 지정)
PERMISSION_SELECT_BOX = (By.CSS_SELECTOR, "div[role='combobox']")
READ_ONLY_OPTION = (By.CSS_SELECTOR, "li[data-value='read_only']")
SAVE_PERMISSION_BTN = (By.CSS_SELECTOR, "button[form='user-grant-form']")

# 권한 삭제 관련
DELETE_PERMISSION_ICON_BTN = (By.CSS_SELECTOR, "button[aria-label='권한 삭제']")
NO_PERMISSION_TEXT = (By.XPATH, "//*[text()='권한이 없습니다.']")

# --- 상태 및 알림 ---
SUCCESS_TOAST = (By.CSS_SELECTOR, "div[role='alert']")
STATUS_ACTIVE_TAG = (By.CSS_SELECTOR, ".MuiChip-colorSuccess")
DELETING_STATUS = (By.XPATH, "//*[contains(text(), '삭제 중')]")

# --- 동적 로케이터 (함수) ---
def BUCKET_ROW_BY_NAME(name):
    return (By.XPATH, f"//h5[text()='{name}'] | //td[text()='{name}']")

def USER_ROW_BY_NAME(name):
    return (By.XPATH, f"//tr[contains(., '{name}')]")

def USER_OPTION_FROM_LIST(name):
    return (By.XPATH, f"//li[@role='option']//p[text()='{name}']")

def GRANT_TEXT_BY_USER(user_name):
    return (By.XPATH, f"//tr[contains(., '{user_name}')]//td[2]")