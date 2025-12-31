from selenium.webdriver.common.by import By

USERNAME_INPUT=(By.NAME,"loginId")
PASSWORD_INPUT=(By.NAME,"password")
LOGIN_BTN=(By.CSS_SELECTOR,"button[type='submit']")
PROFILE_BTN=(By.CSS_SELECTOR,"button.MuiAvatar-root")

# 방화벽 규칙
FIREWALL_RULE_ROWS=(By.CSS_SELECTOR,"tbody.MuiTableBody-root tr")
RULE_MORE_BTN=(By.CSS_SELECTOR,"button:has(svg[data-testid='MoreVertIcon'])")
RULE_MENU=(By.CSS_SELECTOR,"ul.MuiMenu-list")
RULE_MENU_EDIT=(By.CSS_SELECTOR,"li:has(svg[data-testid='EditIcon'])")
RULE_MENU_DELETE=(By.CSS_SELECTOR,"li:has(svg[data-testid='DeleteIcon'])")

ADD_RULE_BTN=(By.CSS_SELECTOR,"button:has(svg[data-testid='AddIcon'])")
DIALOG=(By.CSS_SELECTOR,"div.MuiDialogContent-root")
PROTO_RADIOS=(By.CSS_SELECTOR,"input[name='proto']")
ACTION_RADIOS=(By.CSS_SELECTOR,"input[name='action']")
RULE_SUBMIT_BTN=(By.CSS_SELECTOR,"div.MuiDialogActions-root button.MuiButton-containedPrimary")

CONFIRM_DELETE_BTN=(By.CSS_SELECTOR,"div.MuiDialogActions-root button.MuiButton-containedError")
MODAL_BACKDROP=(By.CSS_SELECTOR,"div.MuiBackdrop-root")

# 공인 IP
CREATE_ICON=(By.CSS_SELECTOR,"[data-testid='plusIcon']")
MODAL_CREATE_BTN=(By.CSS_SELECTOR,"button[type='submit']")
PUBLIC_IP_TABLE_ROWS=(By.CSS_SELECTOR,"tbody.MuiTableBody-root tr")
PUBLIC_IP_ROW_IP_CELL=(By.CSS_SELECTOR,"td:first-child")

ZONE_DROPDOWN = (By.CSS_SELECTOR, "div.MuiSelect-select")
ZONE_OPTION = (By.CSS_SELECTOR, "li.MuiMenuItem-root")

NIC_AUTOCOMPLETE_INPUT=(By.CSS_SELECTOR,"input.MuiAutocomplete-input")
NIC_DROPDOWN_BTN=(By.CSS_SELECTOR,"button[aria-label='Open']")
NIC_OPTION=(By.CSS_SELECTOR,"li[role='option']")
NIC_CLEAR_BTN=(By.CSS_SELECTOR,"button[aria-label='Clear']")
SAVE_BTN=(By.CSS_SELECTOR,"button.MuiButton-containedPrimary")

EDIT_BTN=(By.CSS_SELECTOR,"button.MuiButton-containedPrimary")
DELETE_BTN=(By.CSS_SELECTOR,"button.MuiButton-outlinedError")