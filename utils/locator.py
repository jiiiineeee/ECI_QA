<<<<<<< Updated upstream
USERNAME_INPUT = ()
PASSWORD_INPUT = ()
LOGIN_BTN = ()
=======
from selenium.webdriver.common.by import By

USERNAME_INPUT = (By. NAME, "loginId")
PASSWORD_INPUT = (By. NAME, "password")
LOGIN_BTN = (By. XPATH, "//button[text()='로그인']")
PROFILE_BTN = (By.CSS_SELECTOR, "button.MuiAvatar-root")
>>>>>>> Stashed changes
