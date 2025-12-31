from selenium.webdriver.common.by import By

# =========================
# AUTH / LOGIN
# =========================
AUTH_USERNAME_INPUT = (By.NAME, "loginId")
AUTH_PASSWORD_INPUT = (By.NAME, "password")
AUTH_LOGIN_BTN = (By.CSS_SELECTOR, "button[type='submit']")
AUTH_PROFILE_BTN = (By.CSS_SELECTOR, "button.MuiAvatar-root")


# =========================
# FIREWALL RULE
# =========================
FW_RULE_ROWS = (By.CSS_SELECTOR, "tbody.MuiTableBody-root tr")
FW_RULE_MORE_BTN = (By.CSS_SELECTOR, "button:has(svg[data-testid='MoreVertIcon'])")
FW_RULE_MENU = (By.CSS_SELECTOR, "ul.MuiMenu-list")
FW_RULE_EDIT = (By.CSS_SELECTOR, "li:has(svg[data-testid='EditIcon'])")
FW_RULE_DELETE = (By.CSS_SELECTOR, "li:has(svg[data-testid='DeleteIcon'])")

FW_ADD_RULE_BTN = (By.CSS_SELECTOR, "button:has(svg[data-testid='AddIcon'])")
FW_DIALOG = (By.CSS_SELECTOR, "div.MuiDialogContent-root")
FW_PROTO_RADIOS = (By.CSS_SELECTOR, "input[name='proto']")
FW_ACTION_RADIOS = (By.CSS_SELECTOR, "input[name='action']")
FW_SUBMIT_BTN = (By.CSS_SELECTOR, "div.MuiDialogActions-root button.MuiButton-containedPrimary")
FW_DELETE_CONFIRM_BTN = (By.CSS_SELECTOR, "div.MuiDialogActions-root button.MuiButton-containedError")
FW_MODAL_BACKDROP = (By.CSS_SELECTOR, "div.MuiBackdrop-root")


# =========================
# PUBLIC IP
# =========================
PIP_CREATE_ICON = (By.CSS_SELECTOR, "[data-testid='plusIcon']")
PIP_SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")
PIP_TABLE_ROWS = (By.CSS_SELECTOR, "tbody.MuiTableBody-root tr")
PIP_IP_CELL = (By.CSS_SELECTOR, "td:first-child")

PIP_ZONE_DROPDOWN = (By.CSS_SELECTOR, "div.MuiSelect-select")
PIP_ZONE_OPTION = (By.CSS_SELECTOR, "li.MuiMenuItem-root")

PIP_NIC_AUTOCOMPLETE = (By.CSS_SELECTOR, "input.MuiAutocomplete-input")
PIP_NIC_OPEN_BTN = (By.CSS_SELECTOR, "button[aria-label='Open']")
PIP_NIC_OPTION = (By.CSS_SELECTOR, "li[role='option']")
PIP_NIC_CLEAR_BTN = (By.CSS_SELECTOR, "button[aria-label='Clear']")

PIP_SAVE_BTN = (By.CSS_SELECTOR, "button[type='submit']")


# =========================
# NETWORK MENU
# =========================
NET_ICON_BTN = (By.CSS_SELECTOR, "div[role='button']:has(svg[data-testid='sitemapIcon'])")
NET_ELICE_BTN = (By.CSS_SELECTOR, "a[href='/eci']")
NET_NIC_MENU = (By.CSS_SELECTOR, "div.MuiList-root > li:nth-of-type(1)")
NET_SBN_MENU = (By.CSS_SELECTOR, "div.MuiList-root > li:nth-of-type(2)")
NET_VN_MENU = (By.CSS_SELECTOR, "div.MuiList-root > li:nth-of-type(3)")

NET_ADD_BTN = (By.CSS_SELECTOR, "button:has(svg[data-testid='plusIcon'])")
NET_NAME_INPUT = (By.NAME, "name")
NET_SUBMIT_BTN = (By.CSS_SELECTOR, "button.MuiLoadingButton-root[type='submit']")

NET_DELETE_BTN = (By.CSS_SELECTOR, "button.MuiButton-root.MuiButton-colorError")
NET_DELETE_CONFIRM_BTN = (By.CSS_SELECTOR, "button.MuiButton-containedError")

NET_EDIT_BTN = (By.CSS_SELECTOR, "button.MuiButton-containedPrimary.MuiButton-root")

NET_CONNECTED_SBN_ID = (By.ID, "mui-component-select-attachedSubnetId")
NET_CONNECTED_VN_ID = (By.ID, "mui-component-select-attachedNetworkId")

NET_NEXT_PAGE_BTN = (By.CSS_SELECTOR, "button[aria-label='Go to next page']")
NET_NAME_COLUMN = (By.CSS_SELECTOR, "tbody.MuiTableBody-root tr td:first-child")


# =========================
# COMPUTE / VM
# =========================
COM_MENU = (By.CSS_SELECTOR, '[data-testid="desktopIcon"]')
COM_DASHBOARD_BTN = (By.XPATH, '//span[text()="대시보드"]/ancestor::div[@role="button"]')
COM_DASHBOARD_TITLE = (By.CSS_SELECTOR, "h5.MuiTypography-h5")

VM_MENU_BTN = (By.XPATH, '//span[text()="가상머신"]/ancestor::div[@role="button"]')
VM_CREATE_BTN = (By.CSS_SELECTOR, 'button svg[data-testid="plusIcon"]')

VM_NAME_INPUT = (By.NAME, "name")
VM_USER_INPUT = (By.NAME, "username")
VM_PASSWORD_INPUT = (By.NAME, "password")
VM_PASSWORD_CONFIRM = (By.NAME, "confirmPassword")

VM_NEXT_BTN = (By.CSS_SELECTOR, "div.MuiBox-root > button:nth-of-type(3)")
VM_SBN_ADD_BTN = (By.CSS_SELECTOR, 'button:has(svg[data-testid="plusIcon"])')
VM_VN_DROPDOWN_BTN = (By.CSS_SELECTOR, 'button:has(svg[data-testid="chevron-downIcon"])')

VM_DRAWER_CREATE_BTN = (By.CSS_SELECTOR, "div.MuiDrawer-paper button.MuiButton-containedPrimary")

VM_STORAGE_TAB = (By.XPATH, '//button[@role="tab"][contains(.,"스토리지")]')
VM_BS_CREATE_BTN = (By.XPATH, "//button[contains(., '새 블록 스토리지 생성')]")

VM_CONFIRM_BTN = (By.CSS_SELECTOR, "button.MuiLoadingButton-root.MuiButton-containedPrimary")

VM_START_BTN = (By.CSS_SELECTOR, 'button:has(svg[data-testid="playIcon"])')
VM_CONNECT_BTN = (By.XPATH, "//button[text()='가상머신 연결']")


# =========================
# OBJECT STORAGE
# =========================
OS_MENU_TEXT = (By.CSS_SELECTOR, "span.MuiTypography-root")

OS_BUCKET_CREATE_MENU = (By.XPATH, "//button[text()='버킷 생성']")
OS_BUCKET_NAME_INPUT = (By.NAME, "name")
OS_BUCKET_CREATE_BTN = (By.XPATH, "//button[text()='버킷 생성하기']")

OS_BUCKET_TITLE = (By.CSS_SELECTOR, "h5.MuiTypography-root")
OS_BUCKET_DELETE_BTN = (By.XPATH, "//button[text()='삭제']")
OS_BUCKET_EDIT_BTN = (By.XPATH, "//button[text()='수정']")

OS_BUCKET_SIZE_INPUT = (By.NAME, "sizeGib")
OS_BUCKET_SAVE_BTN = (By.CSS_SELECTOR, "button[type='submit']")

OS_BUCKET_SIZE_TEXT = (By.CSS_SELECTOR, "p.MuiTypography-body2")
OS_BUCKET_NAME_IN_LIST = (By.CSS_SELECTOR, "p.MuiTypography-root.css-1isos28")

OS_DETAIL_DELETE_BTN = (By.CSS_SELECTOR, "button.MuiButton-outlinedError")
OS_DELETE_CONFIRM_BTN = (By.CSS_SELECTOR, "button.MuiButton-containedError")

OS_USER_CREATE_BTN = (By.CSS_SELECTOR, "div.MuiBox-root button.MuiButton-containedPrimary")
OS_USER_EDIT_BTN = (By.CSS_SELECTOR, "button.MuiButton-containedPrimary")
OS_USER_DELETE_BTN = (By.CSS_SELECTOR, "button.MuiButton-outlinedError")
OS_USER_DELETE_CONFIRM_BTN = (By.CSS_SELECTOR, "div.MuiDialog-root button.MuiButton-containedError")

OS_GRANT_ADD_BTN = (By.XPATH, "//button[contains(., '권한 추가')]")
OS_COMBOBOX = (By.CSS_SELECTOR, "div[role='combobox']")
OS_COMBO_ITEM = (By.CSS_SELECTOR, "li.MuiMenuItem-root")

OS_GRANTED_BUCKET_NAME = (By.CSS_SELECTOR, "table.MuiTable-root p.MuiTypography-body2")
OS_GRANT_EDIT_BTN = (By.CSS_SELECTOR, "button[aria-label='권한 수정']")
OS_GRANT_DELETE_BTN = (By.CSS_SELECTOR, "button[aria-label='권한 삭제']")
