from selenium import webdriver
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
import time

def test_add_to_cart():

    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")
    login = LoginPage(driver)
    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.click_login()
    inventory = InventoryPage(driver)
    inventory.add_product_to_cart()
    inventory.open_cart()
    time.sleep(3)
    print("Product Added Successfully")
    driver.quit()