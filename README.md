# SauceDemo - Automatización de Pruebas con Selenium

Proyecto de testing automatizado para la web [SauceDemo](https://www.saucedemo.com/), cubriendo el flujo completo desde el login hasta la finalización de compra. Implementado con el patrón Page Object Model (POM).

##  Tecnologías utilizadas

| Herramienta | Descripción |
|-------------|-------------|
| Python 3.13 | Lenguaje base |
| pytest | Framework de testing |
| Selenium 4 | Automatización del navegador |
| pytest-html | Generación de reportes HTML |
| Microsoft Edge | Navegador utilizado |

## Estructura del proyecto

## Estructura del proyecto
saucedemo/
├── pages/
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   └── test_saucedemo.py
├── utils/
│   └── helpers.py
├── reports/
│   └── reporte.html
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md

## Patrón Page Object Model (POM)

Cada página de la aplicación tiene su propia clase con sus métodos, lo que permite:
- Reutilización de código
- Tests más limpios y legibles
- Mantenimiento más sencillo

## Instalación

1. Clonar el repositorio:
bash
git clone <https://github.com/kenyaC17/Saucedemo-TestinAutomation.git>
cd saucedemo


2. Crear entorno virtual:
bash
python -m venv venv
venv\Scripts\activate


3. Instalar dependencias:
bash
pip install -r requirements.txt


## Ejecución

Correr todos los tests:
bash
python -m pytest tests/test_saucedemo.py -v


Generar reporte HTML:
bash
python -m pytest tests/test_saucedemo.py -v --html=reports/reporte.html --self-contained-html


## Casos de prueba

| Test | Descripción | Módulo |
|------|-------------|--------|
| test_login_exitoso | Login con credenciales válidas | Login |
| test_login_locked_out | Login con usuario bloqueado | Login |
| test_login_password_erroneo | Login con contraseña incorrecta | Login |
| test_login_campos_vacios | Login con campos vacíos | Login |
| test_acceso_directo_sin_login | Acceso directo sin sesión activa | Login |
| test_filtro_precio_ascendente | Ordenamiento por precio low to high | Inventario |
| test_filtro_nombre_za | Ordenamiento por nombre Z-A | Inventario |
| test_detalle_producto | Ver detalle de producto | Inventario |
| test_agregar_producto_al_carrito | Agregar producto y verificar badge | Carrito |
| test_boton_cambia_a_remove | Botón cambia de Add to cart a Remove | Carrito |
| test_eliminar_producto_del_carrito | Eliminar producto desde el carrito | Carrito |
| test_persistencia_carrito | Carrito persiste al navegar | Carrito |
| test_checkout_campos_vacios | Checkout sin completar campos | Checkout |
| test_checkout_sin_apellido | Checkout sin apellido | Checkout |
| test_checkout_sin_codigo_postal | Checkout sin código postal | Checkout |
| test_calculo_total_e_impuestos | Verificar item total + tax = total | Checkout |
| test_finalizacion_compra | Finalizar compra y carrito vacío | Checkout |
| test_logout | Logout desde el menú | Navegación |

## Aplicación bajo prueba

**SauceDemo** 
- URL: https://www.saucedemo.com/
- Usuario: `standard_user`
- Contraseña: `secret_sauce`

##  Autora

**Kenya Contreras** — QA Automation  
[LinkedIn](https://www.linkedin.com/in/kenya-contreras-2bb75a240k) | [Portfolio](https://kenyac17.github.io/MyPortfolio/)