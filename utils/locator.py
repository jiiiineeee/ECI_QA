from selenium.webdriver.common.by import By

USERNAME_INPUT = (By.NAME, "loginId")
PASSWORD_INPUT = (By.NAME, "password")
LOGIN_BTN = (By.XPATH, "//button[text()='로그인']")
PROFILE_BTN = (By.CSS_SELECTOR, "button.MuiAvatar-root")

# --- Object storage Locator ---
MENU_SPAN = (By.CSS_SELECTOR, "span.MuiTypography-root")

# 버킷 생성 관련
CREATE_BUCKET_MENU_BTN = (By.XPATH, "//button[text()='버킷 생성']")
BUCKET_NAME_INPUT = (By.NAME, "name")
SUBMIT_BUCKET_BTN = (By.XPATH, "//button[text()='버킷 생성하기']")

# 상세 페이지 내 확인용
DETAIL_BUCKET_NAME = (By.CSS_SELECTOR, "h5.MuiTypography-root")
DELETE_BUCKET_BTN = (By.XPATH, "//button[text()='삭제']")
EDIT_BUCKET_BTN = (By.XPATH, "//button[text()='수정']")

# 버킷 사이즈 수정 관련
SIZE_INPUT = (By.NAME, "sizeGib")
SAVE_BTN = (By.CSS_SELECTOR, "button[type='submit']")
DISPLAYED_SIZE = (By.CSS_SELECTOR, "p.MuiTypography-root.MuiTypography-body2")
BUCKET_NAME_IN_LIST = (By.CSS_SELECTOR, "p.MuiTypography-root.css-1isos28")
SPECIFIC_SIZE_TEXT = "//p[contains(text(), '{size} GB')]"
DETAIL_DELETE_BTN = (By.CSS_SELECTOR, "button.MuiButton-outlinedError") #팝업창
POPUP_DELETE_CONFIRM_BTN = (By.CSS_SELECTOR, "button.MuiButton-containedError")
SUBMIT_USER_BTN = (By.CSS_SELECTOR, "button.MuiButton-containedPrimary:not([type='submit'])")
USER_CREATE_OPEN_BTN = (By.CSS_SELECTOR, "div.MuiBox-root button.MuiButton-containedPrimary")

USER_EDIT_BTN = (By.CSS_SELECTOR, "button.MuiButton-containedPrimary") # 상세페이지 상단 '수정'
USER_DELETE_OPEN_BTN = (By.CSS_SELECTOR, "button.MuiButton-outlinedError")
USER_DELETE_CONFIRM_BTN = (By.CSS_SELECTOR, "div.MuiDialog-root button.MuiButton-containedError") #팝업내삭제버튼
# 권한
GRANT_ADD_OPEN_BTN = (By.XPATH, "//button[contains(., '권한 추가')]")
SELECT_COMBOBOX = (By.CSS_SELECTOR, "div[role='combobox']")
SELECT_LIST_ITEM = (By.CSS_SELECTOR, "li.MuiMenuItem-root")
GRANTED_BUCKET_NAME = (By.CSS_SELECTOR, "table.MuiTable-root p.MuiTypography-body2")
GRANT_EDIT_BTN = (By.CSS_SELECTOR, "button[aria-label='권한 수정']")
GRANT_PERMISSION_TEXT = (By.XPATH, "//td[contains(@class, 'MuiTableCell-body')]")
GRANT_DELETE_ICON = (By.CSS_SELECTOR, "button[aria-label='권한 삭제']")
USER_NAME_LIST = (By.CSS_SELECTOR, "p.MuiTypography-root.css-1isos28")
USER_CREATE_OPEN_BTN = (By.XPATH, "//button[contains(., '사용자 생성')]")