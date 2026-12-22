# SauceDemo | Automatización web con Python y Playwright

## Objetivo

Automatizar un flujo funcional de compra en SauceDemo, desde el inicio de sesión hasta la validación del carrito.

## Aplicación bajo prueba

https://www.saucedemo.com/

## Tecnologías

- Python
- Playwright
- pytest
- Git y GitHub

## Cobertura

- Inicio de sesión con usuario de prueba.
- Validación de acceso al inventario.
- Verificación de los seis productos del catálogo.
- Comprobación de nombres, precios y controles de compra.
- Incorporación de productos al carrito.
- Eliminación de un producto y validación de la cantidad restante.

## Estructura

- `test_saucedemo.py`: pruebas automatizadas.
- `requirements.txt`: dependencias del proyecto.

## Instalación

```bash
python -m venv .venv
```

En Windows:

```bash
.venv\Scripts\activate
```

En Linux o macOS:

```bash
source .venv/bin/activate
```

Instalar dependencias y navegador:

```bash
pip install -r requirements.txt
python -m playwright install chromium
```

## Ejecución

Desde esta carpeta:

```bash
pytest -v
```

Las pruebas se ejecutan en Chromium en modo headless, por lo que también pueden ejecutarse en integración continua.

## Datos de prueba

Se utiliza la cuenta pública de demostración `standard_user` y la contraseña de práctica publicada por SauceDemo. No se utilizan credenciales personales.

## Alcance y limitaciones

Este ejercicio valida el acceso al catálogo y operaciones básicas del carrito. No completa una compra ni verifica pagos, inventario real o servicios externos.

El sitio es una aplicación de demostración de terceros. Los resultados pueden variar si cambia su contenido o comportamiento. La publicación del código no implica que se haya ejecutado una nueva prueba en cada actualización del repositorio.
