from utils import locator
from pages.base_page import BasePage
import os
from selenium.common.exceptions import TimeoutException
from dotenv import load_dotenv
load_dotenv()

class ComputePage(BasePage):
    def __init__(self,driver):
        super().__init__(driver)
    
    def is_loaded(self):
        self.wait_visibility_element(locator.COMPUTE_MENU)
    
    def open_compute_menu(self):
        self.wait_visibility_element(locator.COMPUTE_MENU).click()

#-------------DASHBOARD------------
    def open_compute_dashboard(self):
        self.open_compute_menu()
        self.wait_visibility_element(locator.COM_DASHBOARD).click()
        
    def compute_dashboard_loaded(self):    
        return self.wait_presence(locator.COM_DASHBOARD_TEXT).is_displayed()
    
#---------------VM----------------    
    def open_compute_vm(self):
        self.open_compute_menu()        
        self.wait_visibility_element(locator.VM_BTN).click()
       
    def create_vm(self,
                  vm_name = os.getenv("VM_NAME"),
                  user_name = os.getenv("VM_USER_NAME"),
                  user_pw = os.getenv("VM_PW")):
        self.wait_visibility_element(locator.VM_CREATE).click()
        self.wait_presence(locator.VM_NAME_INPUT).send_keys(vm_name)
        self.wait_visibility_element(locator.VM_USER_NAME).send_keys(user_name)
        self.wait_visibility_element(locator.VM_PASSWORD).send_keys(user_pw)
        self.wait_visibility_element(locator.VM_PW_CONFIRM).send_keys(user_pw)
        self.wait_clickable(locator.VM_NEXT_BTN).click()
        self.wait_clickable(locator.VM_SBN_BTN).click()
        self.wait_clickable(locator.VM_VN_BTN).click()
        self.wait_clickable(locator.VM_OPTION_CREATE).click()
        self.wait_invisibility_element(locator.VM_SBN_TEXT, timeout=10)
        self.wait_clickable(locator.VM_NEXT_BTN).click()        
        self.wait_presence(locator.VM_BS_BTN).click()
        self.wait_clickable(locator.VM_OPTION_CREATE).click()
        self.wait_invisibility_element(locator.VM_BS_TEXT,timeout=20)
        self.wait_clickable(locator.VM_NEXT_BTN).click()
        self.wait_clickable(locator.VM_CONFIRM).click()
        return self.wait_visibility_element(locator.VM_START_BTN, timeout=30)
    
    def read_vm(self):
        return self.wait_visibility_element(locator.COM_SELECT).is_displayed()
    
    def update_vm(self,
                  update_text=os.getenv("UPDATE_TEXT")):
        self.wait_visibility_element(locator.COM_SELECT).click()
        self.wait_clickable(locator.COM_UPDATE).click()
        self.wait_visibility_element(locator.VM_NAME_INPUT).send_keys(update_text)
        self.wait_clickable(locator.COM_SUBMIT).click()
        self.wait_visibility_element(locator.VM_START_BTN,timeout=10)
        element = self.wait_visibility_element(locator.COM_UPDATE_TEXT)
        return element.text
    
    def delete_vm(self):
        self.wait_visibility_element(locator.COM_DELETE).click()
        self.wait_visibility_element(locator.BS_CHECKBOX).click()
        self.wait_visibility_element(locator.NIC_CHECKBOX).click()
        self.wait_visibility_element(locator.SNET_CHECKBOX).click()
        self.wait_visibility_element(locator.VNET_CHECKBOX).click()
        self.wait_clickable(locator.COM_CHECK).click()
        self.wait_clickable(locator.COM_DEL_CONFIRM).click()
        try:
            element = self.wait_visibility_element(locator.COM_DELETE_NOTI,timeout=60)
            return element.is_displayed()
        except TimeoutException:
            raise TimeoutException("60초 대기후에도 삭제완료 알림창을 찾을 수 없음")
        except Exception as e:
            raise Exception("vm삭제중 예상치 못한 에러 발생:{e}")
     
#--------------VC---------------    
    def open_compute_vc(self):
        self.open_compute_menu()
        self.wait_visibility_element(locator.VC_BTN).click()
    
    def create_compute_vc(self,
                          vc_name=os.getenv("VC_NAME")):
        self.wait_visibility_element(locator.VC_CREATE).click()
        self.wait_presence(locator.VM_NAME_INPUT).send_keys(vc_name)
        self.wait_clickable(locator.VM_CONFIRM).click()
        try:
            element = self.wait_visibility_element(locator.COM_UPDATE, timeout=10)
            return element.is_displayed()
        except TimeoutException:
            raise TimeoutException("10초 대기후에도 vc생성성공요소 찾지못함")
        except Exception as e:
            raise Exception("vc생성중 예상치 못한 에러 발생")
        
    def read_compute_vc(self):
        return self.wait_visibility_element(locator.COM_SELECT).is_displayed()
        
    def update_compute_vc(self,
                          update_text=os.getenv("UPDATE_TEXT")):
        self.wait_visibility_element(locator.COM_SELECT).click()
        self.wait_visibility_element(locator.VM_CONNECT_BTN,timeout=10)
        self.wait_clickable(locator.COM_UPDATE).click()
        self.wait_visibility_element(locator.VM_NAME_INPUT).send_keys(update_text)
        self.wait_clickable(locator.COM_SUBMIT).click()
        self.wait_visibility_element(locator.VM_CONNECT_BTN,timeout=10)
        element = self.wait_visibility_element(locator.COM_UPDATE_TEXT)
        return element.text
    
    def delete_compute_vc(self):
        self.wait_visibility_element(locator.COM_DELETE).click()
        self.wait_clickable(locator.COM_CHECK).click()
        self.wait_clickable(locator.COM_DEL_CONFIRM).click()
        try:
            element = self.wait_visibility_element(locator.COM_DELETE_NOTI,timeout=30)
            return element.is_displayed()
        except TimeoutException:
            raise TimeoutException("60초 대기후에도 삭제완료 알림창을 찾을 수 없음")
        except Exception as e:
            raise Exception("vc삭제중 예상치 못한 에러 발생:{e}")