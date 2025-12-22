import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome import options
from pages.login_page import LoginPage
from pages.main_page import MainPage

@pytest.fixture
def browser():
    driver = webdriver.Chrome(options=options)

    yield driver
    driver.quit()