from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

class InventoryPage:

    def __init__(self, driver):
        self.driver = driver

    def obtener_titulo(self):
        return self.driver.find_element(By.CLASS_NAME, "title").text

    def ordenar_por(self, valor):
        select = Select(self.driver.find_element(By.CSS_SELECTOR, "[data-test='product-sort-container']"))
        select.select_by_value(valor)

    def obtener_precios(self):
        precios = self.driver.find_elements(By.CSS_SELECTOR, "[data-test='inventory-item-price']")
        return [float(p.text.replace("$", "")) for p in precios]

    def obtener_nombres(self):
        nombres = self.driver.find_elements(By.CSS_SELECTOR, "[data-test='inventory-item-name']")
        return [n.text for n in nombres]

    def click_producto(self, nombre):
        self.driver.find_element(By.LINK_TEXT, nombre).click()

    def obtener_nombre_detalle(self):
        return self.driver.find_element(By.CSS_SELECTOR, "[data-test='inventory-item-name']").text

    def agregar_al_carrito(self, producto_id):
        self.driver.find_element(By.ID, f"add-to-cart-{producto_id}").click()

    def obtener_badge_carrito(self):
        return self.driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text

    def ir_al_carrito(self):
        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()