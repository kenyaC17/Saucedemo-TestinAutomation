from selenium.webdriver.common.by import By

class LoginPage:
    URL = "https://www.saucedemo.com/"

    def __init__(self, driver):
        self.driver = driver

    def abrir(self):
        self.driver.get(self.URL)

    def ingresar_usuario(self, usuario):
        self.driver.find_element(By.ID, "user-name").send_keys(usuario)

    def ingresar_password(self, password):
        self.driver.find_element(By.ID, "password").send_keys(password)

    def click_login(self):
        self.driver.find_element(By.ID, "login-button").click()

    def login(self, usuario, password):
        self.abrir()
        self.ingresar_usuario(usuario)
        self.ingresar_password(password)
        self.click_login()

    def obtener_mensaje_error(self):
        return self.driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text