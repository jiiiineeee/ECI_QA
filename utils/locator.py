from selenium.webdriver.common.by import By

USERNAME_INPUT = (By. NAME, "loginId")
PASSWORD_INPUT = (By. NAME, "password")
LOGIN_BTN = (By. XPATH, "//button[text()='로그인']")
<<<<<<< Updated upstream
PROFILE_BTN = (By.CSS_SELECTOR, "button.MuiAvatar-root")

BLOCK_STORAGE_BTN1 = (By. XPATH, "//span[text()='블록 스토리지']/ancestor::div[@role='button']")
BLOCK_STORAGE_BTN = (By. XPATH, "//div[@role='button' and .//span[text()='블록 스토리지']]")
SNAPSHOT_BTN = (By. XPATH, "//div[@role='button' and .//span[text()='스냅샷']]")
=======
PROFILE_BTN = (By.CSS_SELECTOR, "button.MuiAvatar-root")
>>>>>>> Stashed changes
