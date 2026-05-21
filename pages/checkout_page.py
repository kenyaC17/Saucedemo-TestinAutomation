from selenium.webdriver.common.by import By

class CheckoutPage:

    def __init__(self, driver):
        self.driver = driver

    def completar_formulario(self, nombre, apellido, codigo_postal):
        self.driver.find_element(By.ID, "first-name").send_keys(nombre)
        self.driver.find_element(By.ID, "last-name").send_keys(apellido)
        self.driver.find_element(By.ID, "postal-code").send_keys(codigo_postal)

    def click_continuar(self):
        self.driver.find_element(By.ID, "continue").click()

    def click_finalizar(self):
        self.driver.find_element(By.ID, "finish").click()

    def obtener_mensaje_error(self):
        return self.driver.find_element(By.CSS_SELECTOR, "[data-test='error']").text

    def obtener_item_total(self):
        texto = self.driver.find_element(By.CLASS_NAME, "summary_subtotal_label").text
        return float(texto.split("$")[1])

    def obtener_tax(self):
        texto = self.driver.find_element(By.CLASS_NAME, "summary_tax_label").text
        return float(texto.split("$")[1])

    def obtener_total(self):
        texto = self.driver.find_element(By.CLASS_NAME, "summary_total_label").text
        return float(texto.split("$")[1])

    def obtener_badges_carrito(self):
        return self.driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")

    def obtener_url(self):
        return self.driver.current_url