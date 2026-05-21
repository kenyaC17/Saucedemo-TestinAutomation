from selenium.webdriver.common.by import By

class CartPage:

    def __init__(self, driver):
        self.driver = driver

    def obtener_productos(self):
        return self.driver.find_elements(By.CSS_SELECTOR, "[data-test='inventory-item']")

    def eliminar_producto(self, producto_id):
        self.driver.find_element(By.ID, f"remove-{producto_id}").click()

    def obtener_badge_carrito(self):
        badges = self.driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")
        return badges[0].text if badges else "0"

    def ir_a_checkout(self):
        self.driver.find_element(By.ID, "checkout").click()

    def continuar_comprando(self):
        self.driver.find_element(By.ID, "continue-shopping").click()