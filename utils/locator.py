from selenium.webdriver.common.by import By

USERNAME_INPUT = (By.NAME, "loginId")
PASSWORD_INPUT = (By.NAME, "password")
LOGIN_BTN = (By.CSS_SELECTOR, "button[type='submit']")
PROFILE_BTN = (By.CSS_SELECTOR, "button.MuiAvatar-root")
#---network1----
NETWORK_ICON_BTN = (By.CSS_SELECTOR, "div[role='button']:has(svg[data-testid='sitemapIcon'])")
ELICE_BTN = (By.CSS_SELECTOR, "a[href='/eci']")
NETWORK_NIC_BTN = (By.CSS_SELECTOR, "div.MuiList-root > li:nth-of-type(1)")
NETWORK_SBN_BTN = (By.CSS_SELECTOR, "div.MuiList-root > li:nth-of-type(2)")
NETWORK_VN_BTN = (By.CSS_SELECTOR, "div.MuiList-root > li:nth-of-type(3)")
ADD_BTN = (By.CSS_SELECTOR, "button:has(svg[data-testid='plusIcon'])")
NAME_FIELD = (By.NAME, "name")
SUBMIT_BTN = (By.CSS_SELECTOR, "button.MuiLoadingButton-root[type='submit']")
DELETE_BTN = (By.CSS_SELECTOR, "button.MuiButton-root.MuiButton-colorError")
DELETE_SUBMIT_BTN = (By.CSS_SELECTOR, "button.MuiButton-root.MuiButton-containedError")
EDIT_BTN = (By.CSS_SELECTOR, "button.MuiButton-containedPrimary.MuiButton-root")
CONNECTED_SBN_ID = (By.ID, "mui-component-select-attachedSubnetId")
CONNECTED_VN_ID = (By.CSS_SELECTOR, "[autocomplete='off']")
NEXT_BTN = (By.CSS_SELECTOR, "button[aria-label='Go to next page']")
NAME_COLUMN_LOCATOR = (By.CSS_SELECTOR, "tbody.MuiTableBody-root tr td:first-child")
NETWORK_TABLE_ROWS=(By.CSS_SELECTOR,"tbody.MuiTableBody-root tr")

#--Compute----
COMPUTE_MENU = (By.CSS_SELECTOR,'[data-testid="desktopIcon"]')
COM_DASHBOARD = (By.XPATH, '//span[text()="대시보드"]/ancestor::div[@role="button"]')
COM_DASHBOARD_TEXT = (By.CSS_SELECTOR, "h5.MuiTypography-h5")
VM_BTN = (By.XPATH, '//span[text()="가상머신"]/ancestor::div[@role="button"]')
VM_CREATE = (By.CSS_SELECTOR, 'button svg[data-testid="plusIcon"]')
VM_NAME_INPUT = (By.CSS_SELECTOR,'input[type="text"][name="name"]')
VM_USER_NAME = (By.CSS_SELECTOR, 'input[type="text"][name="username"]')
VM_PASSWORD = (By.CSS_SELECTOR, 'input[type="password"][name="password"]')
VM_PW_CONFIRM = (By.CSS_SELECTOR, 'input[type="password"][name="confirmPassword"]')
VM_NEXT_BTN = (By.CSS_SELECTOR, 'div.MuiBox-root > button:nth-of-type(3)')
VM_SBN_BTN = (By.CSS_SELECTOR, 'button:has(svg[data-testid="plusIcon"])')
VM_VN_BTN = (By.CSS_SELECTOR,'button:has(svg[data-testid="chevron-downIcon"])')
VM_OPTION_CREATE = (By.CSS_SELECTOR,'div.MuiDrawer-paper button.MuiButton-containedPrimary')
VM_STORAGE = (By.XPATH,'//button[@role="tab"][contains(., "스토리지")]')
VM_BS_BTN = (By.XPATH, "//button[contains(., '새 블록 스토리지 생성')]")
VM_CONFIRM = (By.CSS_SELECTOR,'button.MuiLoadingButton-root.MuiButton-containedPrimary')
BS_CHECKBOX = (By.CSS_SELECTOR, "div[role='dialog'] tbody tr:nth-of-type(1) .MuiCheckbox-root")
NIC_CHECKBOX = (By.CSS_SELECTOR, "div[role='dialog'] tbody tr:nth-of-type(2) .MuiCheckbox-root")
SNET_CHECKBOX = (By.CSS_SELECTOR, "div[role='dialog'] tbody tr:nth-of-type(3) .MuiCheckbox-root")
VNET_CHECKBOX = (By.CSS_SELECTOR, "div[role='dialog'] tbody tr:nth-of-type(4) .MuiCheckbox-root")    
VC_BTN = (By.XPATH, '//span[text()="가상 클러스터"]/ancestor::div[@role="button"]')
VC_CREATE = (By.CSS_SELECTOR, 'button:has([data-testid="plusIcon"])')    
COM_SELECT = (By.XPATH,'//td[contains(text(), "Team1(E2E)")]')
COM_SUBMIT =(By.CSS_SELECTOR,'button[type="submit"]')
COM_UPDATE = (By.CSS_SELECTOR,'button.MuiButton-containedPrimary.MuiButton-sizeSmall')
COM_DELETE = (By.CSS_SELECTOR, 'button.MuiButton-outlinedError[type="button"]')
COM_CHECK = (By.CSS_SELECTOR,'div[role="dialog"] label.MuiFormControlLabel-root')
COM_DEL_CONFIRM =(By.CSS_SELECTOR,'button.MuiLoadingButton-root.MuiButton-colorError')
VM_START_BTN = (By.CSS_SELECTOR,'button:has(svg[data-testid="playIcon"])')
VM_SBN_TEXT = (By.XPATH, "//h6[text()='서브넷 생성']")
VM_BS_TEXT = (By.XPATH, "//h6[text()='블록 스토리지 생성']")
COM_UPDATE_TEXT = (By.CSS_SELECTOR, "h5.MuiTypography-h5")
COM_DELETE_NOTI =(By.ID, "notistack-snackbar")
VM_CONNECT_BTN = (By.XPATH, "//button[text()='가상머신 연결']")
#------------
# --- Object storage Locator ---
MENU_SPAN = (By.CSS_SELECTOR, "span.MuiTypography-root")
CREATE_BUCKET_MENU_BTN = (By.XPATH, "//button[text()='버킷 생성']")
BUCKET_NAME_INPUT = (By.NAME, "name")
SUBMIT_BUCKET_BTN = (By.XPATH, "//button[text()='버킷 생성하기']") #사유:다른 버튼이랑 혼동함
DETAIL_BUCKET_NAME = (By.CSS_SELECTOR, "h5.MuiTypography-root")
DELETE_BUCKET_BTN = (By.XPATH, "//button[text()='삭제']")#사유:다른 버튼이랑 혼동함
EDIT_BUCKET_BTN = (By.XPATH, "//button[text()='수정']") #사유:다른 버튼이랑 혼동함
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
GRANT_ADD_OPEN_BTN = (By.XPATH, "//button[contains(., '권한 추가')]") #사유:다른 버튼이랑 혼동함
SELECT_COMBOBOX = (By.CSS_SELECTOR, "div[role='combobox']")
SELECT_LIST_ITEM = (By.CSS_SELECTOR, "li.MuiMenuItem-root")
GRANTED_BUCKET_NAME = (By.CSS_SELECTOR, "table.MuiTable-root p.MuiTypography-body2")
GRANT_EDIT_BTN = (By.CSS_SELECTOR, "button[aria-label='권한 수정']")
GRANT_PERMISSION_TEXT = (By.XPATH, "//td[contains(@class, 'MuiTableCell-body')]") #사유:다른 버튼이랑 혼동함
GRANT_DELETE_ICON = (By.CSS_SELECTOR, "button[aria-label='권한 삭제']")
USER_NAME_LIST = (By.CSS_SELECTOR, "p.MuiTypography-root.css-1isos28")
USER_CREATE_OPEN_BTN = (By.XPATH, "//button[contains(., '사용자 생성')]") #사유:다른 버튼이랑 혼동함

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

# 블록 스토리지
BS_ROLE_BTN = (By.CSS_SELECTOR, "div.MuiListItemButton-root:has(svg[data-testid='databaseIcon'])")
BS_PAGE_BTN = (By.CSS_SELECTOR, "div.MuiList-root > li:nth-of-type(1)")
SS_PAGE_BTN = (By.CSS_SELECTOR, "div.MuiList-root > li:nth-of-type(2)")
SS_SCHEDULER_PAGE_BTN = (By.CSS_SELECTOR, "div.MuiList-root > li:nth-of-type(3)")

BS_CREATE_BTN = (By.CSS_SELECTOR, "button:has([data-testid='plusIcon'])")
BS_SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")
BS_EDIT_BTN = (By.CSS_SELECTOR, "button.MuiButton-containedPrimary")
BS_DELETE_BTN = (By.CSS_SELECTOR, "button.MuiButton-colorError")
BS_SAVE_BTN = (By.CSS_SELECTOR, "button[type='submit'].MuiButton-containedPrimary")
BS_DELETE_CONFIRM_BTN = (By.CSS_SELECTOR, "button.MuiButton-containedError")
BS_SS_SUBMIT_BTN = (By.XPATH, "//button[text()='생성' and contains(@class, 'MuiButton-root')]")

BS_NAME_INPUT = (By.NAME, "name")

SNAPSHOT_CREATE_BTN = (By.CSS_SELECTOR, "button:has([data-testid='plusIcon'])")
SNAPSHOT_SEL_BS = (By.CSS_SELECTOR, "input[placeholder='블록 스토리지를 선택하세요']")
SNAPSHOT_SEL_BS_T1 = (By.XPATH, "//li[contains(@class, 'MuiAutocomplete-option') and contains(., 'disk-t1')]")

SNAPSHOT_SCHEDULER_CREATE_BTN = (By.CSS_SELECTOR, "button:has([data-testid='plusIcon'])")

DISK_T1 = (By.XPATH, "//tr[td[text()='disk-t1']]")
DISK_T1_1 = (By.XPATH, "//tr[td[text()='disk-t1-1']]")
SNAPSHOT_T1_BS = (By.XPATH, "//tr[td[.//p[contains(text(), 'snapshot-1')]]]")
SNAPSHOT_T1 = (By.XPATH, "//tr[td[text()='snapshot-t1']]")
SNAPSHOT_T1_1 = (By.XPATH, "//tr[td[text()='snapshot-t1-1']]")
SNAPSHOT_SCHEDULER_T1 = (By.XPATH, "//tr[td[text()='snapshot-scheduler-t1']]")
SNAPSHOT_SCHEDULER_T1_1 = (By.XPATH, "//tr[td[text()='snapshot-scheduler-t1-1']]")