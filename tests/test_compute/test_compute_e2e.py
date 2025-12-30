import pytest
import time
from pages.login_page import LoginPage
from pages.compute_page import ComputePage


def test_com_dashboard_e2e(browser_open):
    compute_page = ComputePage(browser_open)
    compute_page.open_compute_dashboard()
    assert compute_page.compute_dashboard_loaded()

def test_com_vm_e2e(browser_open):
    compute_page = ComputePage(browser_open)
    compute_page.open_compute_vm()
    assert compute_page.compute_vm_loaded()
    
def test_com_vm_crud_e2e(browser_open):
    compute_page = ComputePage(browser_open)
    compute_page.open_compute_vm()
    compute_page.create_vm()
    compute_page.open_compute_vm()
    compute_page.update_vm()
    compute_page.delete_vm()
    
def test_com_vc_e2e(browser_open):
    compute_page = ComputePage(browser_open)
    compute_page.open_compute_vc()
    assert compute_page.compute_vc_loaded()
    
def test_com_vc_crud_e2e(browser_open):
    compute_page = ComputePage(browser_open)
    compute_page.open_compute_vc()
    compute_page.create_compute_vc()
    compute_page.open_compute_vc()
    compute_page.update_compute_vc()
    compute_page.delete_compute_vc()

 