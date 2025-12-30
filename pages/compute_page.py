from selenium.webdriver.common.by import By
from selenium import webdriver
from utils import locator
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage
from utils import locator
import requests
import os
import time
from selenium.webdriver.support import expected_conditions as EC

class ComputePage(BasePage):
    #utils->locator.py
    COMPUTE_MENU = (By.CSS_SELECTOR,'[data-testid="desktopIcon"]')

    COM_DASHBOARD = (By.XPATH, '//span[text()="대시보드"]/ancestor::div[@role="button"]')
    COM_DASHBOARD_TEXT = (By.CSS_SELECTOR, "h5.MuiTypography-h5")

    VM_BTN = (By.XPATH, '//span[text()="가상머신"]/ancestor::div[@role="button"]')
    VM_TEXT = (By.XPATH, "//h5[text()='가상머신']")
    VM_CREATE = (By.CSS_SELECTOR, 'button svg[data-testid="plusIcon"]')
    VM_NAME_INPUT = (By.CSS_SELECTOR,'input[type="text"][name="name"]')
    VM_USER_NAME = (By.CSS_SELECTOR, 'input[type="text"][name="username"]')
    VM_PASSWORD = (By.CSS_SELECTOR, 'input[type="password"][name="password"]')
    VM_PW_CONFIRM = (By.CSS_SELECTOR, 'input[type="password"][name="confirmPassword"]')
    VM_NEXT_BTN = (By.CSS_SELECTOR, 'div.MuiBox-root > button:nth-of-type(3)')
    VM_SBN_BTN = (By.CSS_SELECTOR, 'button:has(svg[data-testid="plusIcon"])')
    # VM_SBN_NAME = (By.CSS_SELECTOR,'div.MuiDrawer-paper input[placeholder="서브넷의 이름을 입력하세요"]')
    VM_VN_BTN = (By.CSS_SELECTOR,'button:has(svg[data-testid="chevron-downIcon"])')
    VM_SBN_CREATE = (By.CSS_SELECTOR,'div.MuiDrawer-paper button.MuiButton-containedPrimary')
    VM_STORAGE = (By.XPATH,'//button[@role="tab"][contains(., "스토리지")]')
    VM_BS_BTN = (By.XPATH, "//button[contains(., '새 블록 스토리지 생성')]")

    VM_CONFIRM = (By.CSS_SELECTOR,'button.MuiLoadingButton-root.MuiButton-containedPrimary')
    VM_SELECT = (By.XPATH,'//td[contains(text(), "Team1(E2E)")]')
    # Selectors (각 행의 체크박스 span)
    BS_CHECKBOX = (By.CSS_SELECTOR, "div[role='dialog'] tbody tr:nth-of-type(1) .MuiCheckbox-root")
    NIC_CHECKBOX = (By.CSS_SELECTOR, "div[role='dialog'] tbody tr:nth-of-type(2) .MuiCheckbox-root")
    SNET_CHECKBOX = (By.CSS_SELECTOR, "div[role='dialog'] tbody tr:nth-of-type(3) .MuiCheckbox-root")
    VNET_CHECKBOX = (By.CSS_SELECTOR, "div[role='dialog'] tbody tr:nth-of-type(4) .MuiCheckbox-root")
    # VM_DELETE
    
    VC_BTN = (By.XPATH, '//span[text()="가상 클러스터"]/ancestor::div[@role="button"]')
    VC_TEXT = (By.XPATH, "//h5[text()='가상 클러스터']")
    VC_CREATE = (By.CSS_SELECTOR, 'button:has([data-testid="plusIcon"])')
    VC_SUBMIT =(By.CSS_SELECTOR,'button[type="submit"]')
    VC_SELECT = (By.XPATH,'//td[contains(text(), "Team1(E2E)")]')
    VC_UPDATE = (By.CSS_SELECTOR,'button.MuiButton-containedPrimary.MuiButton-sizeSmall')
    VC_DELETE = (By.CSS_SELECTOR, 'button.MuiButton-outlinedError[type="button"]')
    VC_CHECK = (By.CSS_SELECTOR,'div[role="dialog"] label.MuiFormControlLabel-root')
    VC_DEL_CONFIRM =(By.CSS_SELECTOR,'button.MuiLoadingButton-root.MuiButton-colorError')
    
    
    def __init__(self,driver):
        super().__init__(driver)
    
    def is_loaded(self):
        self.wait_visibility_element(self.COMPUTE_MENU)
    
    def open_compute_menu(self):
        self.wait_visibility_element(self.COMPUTE_MENU).click()

#-------------DASHBOARD------------
    def open_compute_dashboard(self):
        self.open_compute_menu()
        self.wait_visibility_element(self.COM_DASHBOARD).click()
        
    def compute_dashboard_loaded(self):    
        return self.wait_presence(self.COM_DASHBOARD_TEXT).is_displayed()
    
#---------------VM----------------    
    def open_compute_vm(self):
        self.open_compute_menu()        
        self.wait_visibility_element(self.VM_BTN).click()
    
    def compute_vm_loaded(self):
        return self.wait_presence(self.VM_TEXT).is_displayed()
    
  
    def create_vm(self):
        self.wait_visibility_element(self.VM_CREATE).click()
        self.wait_presence(self.VM_NAME_INPUT).send_keys("Team1(E2E)-VM")
        self.wait_visibility_element(self.VM_USER_NAME).send_keys("gooreumi")
        self.wait_visibility_element(self.VM_PASSWORD).send_keys("VMcreateteam1")
        self.wait_visibility_element(self.VM_PW_CONFIRM).send_keys("VMcreateteam1")
        self.wait_clickable(self.VM_NEXT_BTN).click()
        self.wait_clickable(self.VM_SBN_BTN).click()
        self.wait_clickable(self.VM_VN_BTN).click()
        self.wait_clickable(self.VM_SBN_CREATE).click()
        self.wait_visibility_element(self.VM_STORAGE).click()
        self.wait_presence(self.VM_BS_BTN).click()
        self.wait_clickable(self.VM_SBN_CREATE).click()
        time.sleep(10)
        self.wait_clickable(self.VM_NEXT_BTN).click()
        self.wait_clickable(self.VM_CONFIRM).click()
        time.sleep(10)
        # 생성
    
    def read_vm(self):
        return self.wait_visibility_element(self.VM_SELECT).is_displayed()
    
    def update_vm(self):
        self.wait_visibility_element(self.VC_SELECT).click()
        self.wait_clickable(self.VC_UPDATE).click()
        self.wait_visibility_element(self.VM_NAME_INPUT).send_keys("update")
        self.wait_clickable(self.VC_SUBMIT).click()

    def delete_vm(self):
        self.wait_visibility_element(self.VC_DELETE).click()
        self.wait_visibility_element(self.BS_CHECKBOX).click()
        self.wait_visibility_element(self.NIC_CHECKBOX).click()
        self.wait_visibility_element(self.SNET_CHECKBOX).click()
        self.wait_visibility_element(self.VNET_CHECKBOX).click()
        self.wait_clickable(self.VC_CHECK).click()
        self.wait_clickable(self.VC_DEL_CONFIRM).click()
        #알람뜨던데 alert 하ㅓ귀찮다....
        time.sleep(30)

        
    
    
    
    
#--------------VC---------------    
    def open_compute_vc(self):
        self.open_compute_menu()
        self.wait_visibility_element(self.VC_BTN).click()
    
    def create_compute_vc(self):
        self.wait_visibility_element(self.VC_CREATE).click()
        self.wait_presence(self.VM_NAME_INPUT).send_keys("Team1(E2E)-VC")
        self.wait_clickable(self.VM_CONFIRM).click()

    def read_compute_vc(self):
        return self.wait_visibility_element(self.VC_SELECT).is_displayed()
        
    def update_compute_vc(self):
        self.wait_visibility_element(self.VC_SELECT).click()
        self.wait_clickable(self.VC_UPDATE).click()
        self.wait_visibility_element(self.VM_NAME_INPUT).send_keys("update")
        self.wait_clickable(self.VC_SUBMIT).click()
    
    def delete_compute_vc(self):
        self.wait_visibility_element(self.VC_DELETE).click()
        self.wait_clickable(self.VC_CHECK).click()
        self.wait_clickable(self.VC_DEL_CONFIRM).click()
    
    def compute_vc_loaded(self):
        return self.wait_presence(self.VC_TEXT).is_displayed()