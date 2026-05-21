from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# ── LOGIN ──────────────────────────────────────────────

def test_login_exitoso(driver):
    """TC-001: Login exitoso con standard_user"""
    page = LoginPage(driver)
    page.login("standard_user", "secret_sauce")
    assert "inventory.html" in driver.current_url

def test_login_locked_out(driver):
    """TC-002: Login con usuario bloqueado"""
    page = LoginPage(driver)
    page.login("locked_out_user", "secret_sauce")
    assert "locked out" in page.obtener_mensaje_error()

def test_login_password_erroneo(driver):
    """TC-003: Login con contraseña incorrecta"""
    page = LoginPage(driver)
    page.login("standard_user", "password_incorrecta")
    assert "do not match" in page.obtener_mensaje_error()

def test_login_campos_vacios(driver):
    """TC-004: Login con campos vacíos"""
    page = LoginPage(driver)
    page.abrir()
    page.click_login()
    assert "Username is required" in page.obtener_mensaje_error()

def test_acceso_directo_sin_login(driver):
    """TC-005: Acceso directo a inventory sin sesión activa"""
    page = LoginPage(driver)
    driver.get("https://www.saucedemo.com/inventory.html")
    assert "can only access" in page.obtener_mensaje_error()

# ── INVENTARIO ─────────────────────────────────────────

def test_filtro_precio_ascendente(driver):
    """TC-006: Ordenamiento por precio low to high"""
    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")
    page = InventoryPage(driver)
    page.ordenar_por("lohi")
    valores = page.obtener_precios()
    assert valores == sorted(valores)

def test_filtro_nombre_za(driver):
    """TC-007: Ordenamiento por nombre Z-A"""
    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")
    page = InventoryPage(driver)
    page.ordenar_por("za")
    nombres = page.obtener_nombres()
    assert nombres == sorted(nombres, reverse=True)

def test_detalle_producto(driver):
    """TC-008: Ver detalle de un producto"""
    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")
    page = InventoryPage(driver)
    page.click_producto("Sauce Labs Backpack")
    assert "inventory-item.html" in driver.current_url
    assert page.obtener_nombre_detalle() == "Sauce Labs Backpack"

# ── CARRITO ────────────────────────────────────────────

def test_agregar_producto_al_carrito(driver):
    """TC-009/TC-014: Agregar producto y verificar badge"""
    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")
    page = InventoryPage(driver)
    page.agregar_al_carrito("sauce-labs-backpack")
    assert page.obtener_badge_carrito() == "1"

def test_boton_cambia_a_remove(driver):
    """TC-010: Botón cambia de Add to cart a Remove"""
    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")
    page = InventoryPage(driver)
    page.agregar_al_carrito("sauce-labs-backpack")
    boton = driver.find_element(By.ID, "remove-sauce-labs-backpack")
    assert boton.text == "Remove"

def test_eliminar_producto_del_carrito(driver):
    """TC-013: Eliminar producto desde el carrito"""
    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")
    inv = InventoryPage(driver)
    inv.agregar_al_carrito("sauce-labs-backpack")
    inv.ir_al_carrito()
    cart = CartPage(driver)
    cart.eliminar_producto("sauce-labs-backpack")
    assert len(cart.obtener_productos()) == 0

def test_persistencia_carrito(driver):
    """TC-015: Carrito persiste al navegar"""
    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")
    inv = InventoryPage(driver)
    inv.agregar_al_carrito("sauce-labs-backpack")
    inv.click_producto("Sauce Labs Backpack")
    driver.back()
    assert inv.obtener_badge_carrito() == "1"

# ── CHECKOUT ───────────────────────────────────────────

def test_checkout_campos_vacios(driver):
    """TC-018: Checkout sin completar ningún campo"""
    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")
    inv = InventoryPage(driver)
    inv.agregar_al_carrito("sauce-labs-backpack")
    inv.ir_al_carrito()
    cart = CartPage(driver)
    cart.ir_a_checkout()
    checkout = CheckoutPage(driver)
    checkout.click_continuar()
    assert "First Name is required" in checkout.obtener_mensaje_error()

def test_checkout_sin_apellido(driver):
    """TC-019: Checkout sin apellido"""
    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")
    inv = InventoryPage(driver)
    inv.agregar_al_carrito("sauce-labs-backpack")
    inv.ir_al_carrito()
    cart = CartPage(driver)
    cart.ir_a_checkout()
    checkout = CheckoutPage(driver)
    checkout.completar_formulario("Kenya", "", "")
    checkout.click_continuar()
    assert "Last Name is required" in checkout.obtener_mensaje_error()

def test_checkout_sin_codigo_postal(driver):
    """TC-020: Checkout sin código postal"""
    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")
    inv = InventoryPage(driver)
    inv.agregar_al_carrito("sauce-labs-backpack")
    inv.ir_al_carrito()
    cart = CartPage(driver)
    cart.ir_a_checkout()
    checkout = CheckoutPage(driver)
    checkout.completar_formulario("Kenya", "Contreras", "")
    checkout.click_continuar()
    assert "Postal Code is required" in checkout.obtener_mensaje_error()

def test_calculo_total_e_impuestos(driver):
    """TC-023/TC-024: Verificar item total + tax = total"""
    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")
    inv = InventoryPage(driver)
    inv.agregar_al_carrito("sauce-labs-backpack")
    inv.ir_al_carrito()
    cart = CartPage(driver)
    cart.ir_a_checkout()
    checkout = CheckoutPage(driver)
    checkout.completar_formulario("Kenya", "Contreras", "1234")
    checkout.click_continuar()
    assert round(checkout.obtener_item_total() + checkout.obtener_tax(), 2) == round(checkout.obtener_total(), 2)

def test_finalizacion_compra(driver):
    """TC-026: Finalizar compra y verificar carrito vacío"""
    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")
    inv = InventoryPage(driver)
    inv.agregar_al_carrito("sauce-labs-backpack")
    inv.ir_al_carrito()
    cart = CartPage(driver)
    cart.ir_a_checkout()
    checkout = CheckoutPage(driver)
    checkout.completar_formulario("Kenya", "Contreras", "1234")
    checkout.click_continuar()
    checkout.click_finalizar()
    assert "checkout-complete.html" in checkout.obtener_url()
    assert len(checkout.obtener_badges_carrito()) == 0

def test_logout(driver):
    """TC-027: Logout desde el menú"""
    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")
    wait = WebDriverWait(driver, 10)
    wait.until(EC.element_to_be_clickable((By.ID, "react-burger-menu-btn"))).click()
    wait.until(EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))).click()
    assert driver.current_url == "https://www.saucedemo.com/"