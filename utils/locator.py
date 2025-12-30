from selenium.webdriver.common.by import By

# 로그인
USERNAME_INPUT = (By.NAME, "loginId")
PASSWORD_INPUT = (By.NAME, "password")
LOGIN_BTN = (By.CSS_SELECTOR, "button[type='submit']")
PROFILE_BTN = (By.CSS_SELECTOR, "button.MuiAvatar-root")

# 방화벽 규칙
FIREWALL_ADD_RULE_BTN = (By.CSS_SELECTOR, "button.MuiButton-containedPrimary svg[data-testid='AddIcon']")
PROTO_RADIOS = (By.CSS_SELECTOR, "div.MuiDialogContent-root input[name='proto']")
ACTION_RADIOS = (By.CSS_SELECTOR, "div.MuiDialogContent-root input[name='action']")
RULE_SUBMIT_BTN = (By.CSS_SELECTOR, "div.MuiDialogActions-root button.MuiButton-containedPrimary")
FIREWALL_RULE_ROWS = (By.CSS_SELECTOR, "tbody.MuiTableBody-root tr")
NO_RULE_TEXT = (By.CSS_SELECTOR, "div.MuiAlert-root")

# 공인 IP
CREATE_ICON = (By.CSS_SELECTOR, "[data-testid='plusIcon']")
MODAL_CREATE_BTN = (By.CSS_SELECTOR, "button[type='submit']")
PUBLIC_IP_TABLE_ROWS = (By.CSS_SELECTOR, "tbody.MuiTableBody-root tr")
PUBLIC_IP_ROW_IP_CELL = (By.CSS_SELECTOR, "td:first-child")

# 공통 수정/삭제
EDIT_BTN = (By.CSS_SELECTOR, "button.MuiButton-containedPrimary")
DELETE_BTN = (By.CSS_SELECTOR, "button.MuiButton-outlinedError")
CONFIRM_DELETE_BTN = (By.CSS_SELECTOR, "div.MuiDialogActions-root button.MuiButton-containedError")

# NIC
NIC_AUTOCOMPLETE_INPUT = (By.CSS_SELECTOR, "input.MuiAutocomplete-input")
NIC_DROPDOWN_BTN = (By.CSS_SELECTOR, "button[aria-label='Open']")
NIC_OPTION = (By.CSS_SELECTOR, "li[role='option']")
NIC_CLEAR_BTN = (By.CSS_SELECTOR, "button[aria-label='Clear']")
SAVE_BTN = (By.CSS_SELECTOR, "button.MuiButton-containedPrimary")
