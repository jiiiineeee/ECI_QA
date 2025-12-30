from selenium.webdriver.common.by import By

# 로그인
USERNAME_INPUT = (By. NAME, "loginId")
PASSWORD_INPUT = (By. NAME, "password")
LOGIN_BTN = (By.CSS_SELECTOR, "button[type='submit']")
PROFILE_BTN = (By.CSS_SELECTOR, "button.MuiAvatar-root")

# 네트워크 > 방화벽 규칙
FIRST_ADD_RULE_BTN = (By.CSS_SELECTOR, "button.MuiButton-containedPrimary")
PROTO_RADIOS = (By.CSS_SELECTOR, "div.MuiDialogContent-root input[name='proto']")
ACTION_RADIOS = (By.CSS_SELECTOR, "div.MuiDialogContent-root input[name='action']")
RULE_SUBMIT_BTN = (By.CSS_SELECTOR, "div.MuiDialogActions-root button.MuiButton-containedPrimary")
NO_RULE_TEXT = (By.CSS_SELECTOR, "p.MuiTypography-body1")

# 네트워크 > 공인 IP
CREATE_ICON = (By.CSS_SELECTOR, "[data-testid='plusIcon']")
MODAL_CREATE_BTN = (By.CSS_SELECTOR, "button[type='submit']")
PUBLIC_IP_TEXT = (By.CSS_SELECTOR, "h5[class*='MuiTypography-h5']")
PUBLIC_IP_CARD = (By.CSS_SELECTOR, "div.MuiPaper-root")

# 삭제
DELETE_BTN = (By.CSS_SELECTOR, "button.MuiButton-outlinedError")
CONFIRM_DELETE_BTN = (By.CSS_SELECTOR, "div.MuiDialogActions-root button.MuiButton-containedError")

