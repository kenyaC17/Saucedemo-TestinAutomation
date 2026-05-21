from selenium import webdriver
from selenium.webdriver.edge.options import Options

def get_driver():
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Edge(options=options)
    return driver

def login(driver, username, password):
    driver.get("https://www.saucedemo.com/")
    driver.find_element("id", "user-name").send_keys(username)
    driver.find_element("id", "password").send_keys(password)
    driver.find_element("id", "login-button").click()