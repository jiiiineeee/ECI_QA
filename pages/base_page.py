from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver: webdriver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def _get_wait_object(self, timeout):
        return WebDriverWait(self.driver, timeout) if timeout else self.wait

    def wait_presence(self, by_locator, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.presence_of_element_located(by_locator))

    def wait_all_presence(self, by_locator, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.presence_of_all_elements_located(by_locator))

    def wait_clickable(self, by_locator, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.element_to_be_clickable(by_locator))

    def wait_visibility_element(self, by_locator, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.visibility_of_element_located(by_locator))

    def wait_visibility_all_element(self, by_locator, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.visibility_of_all_elements_located(by_locator))

    def wait_attrb_include(self, by_locator, attribute: str, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.element_attribute_to_include(by_locator, attribute))
    
    def wait_text_in_attribute(self, by_locator, attribute1: str, attribute2: str, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.text_to_be_present_in_element_attribute(by_locator, attribute1, attribute2))

    def wait_frame_and_switch(self, by_frame, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.frame_to_be_available_and_switch_to_it(by_frame))

    def wait_new_window_opened(self, originale_handles, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.new_window_is_opened(originale_handles))

    def wait_alert(self, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.alert_is_present())

    def wait_text_in_element(self, by_locator, text: str, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.text_to_be_present_in_element(by_locator, text))

    def wait_url_contains(self, by_url: str, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.url_contains(by_url))

    def wait_invisibility_element(self, by_locator, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.invisibility_of_element_located(by_locator))
    
    def wait_text_in_element_value(self, by_locator, value_: str, timeout=None):
        wait = self._get_wait_object(timeout)
        return wait.until(EC.text_to_be_present_in_element_value(by_locator, value_))
    
    def find_element(self, by_locator):
        return self.driver.find_element(*by_locator)
    
    def find_elements(self, by_locator):
        return self.driver.find_elements(*by_locator)
