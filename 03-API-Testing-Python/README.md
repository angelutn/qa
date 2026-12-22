# API Testing | Python y Requests

Ejercicios prácticos de pruebas de API sobre **JSONPlaceholder**, utilizando Python y la biblioteca `requests`.

## Objetivos

- Enviar solicitudes HTTP GET.
- Verificar códigos de estado.
- Validar estructura y contenido de respuestas JSON.
- Comprobar cantidades e identificadores.
- Practicar validaciones negativas con datos de prueba controlados.

## Ejercicios

### 1. Consulta de publicaciones

Archivo: [`test_api_get_posts.py`](test_api_get_posts.py)

Consulta el endpoint `/posts` y realiza comprobaciones sobre:

- Código HTTP 200.
- Cantidad de 100 publicaciones.
- Identificadores de los primeros registros.
- Longitud del título de una publicación.

### 2. Simulación de título vacío

Archivo: [`test_api_validacion_titulos.py`](test_api_validacion_titulos.py)

El ejercicio obtiene publicaciones y modifica **en memoria** el título del registro con índice 6 para simular un dato inválido. Luego recorre los primeros diez registros y comprueba que se detecte exactamente un título vacío.

**Importante:** la modificación es local, sobre la respuesta cargada en Python. No modifica JSONPlaceholder ni demuestra que el servidor entregue un título vacío.

## Tecnologías

- Python
- Requests
- HTTP / REST
- JSON
- Aserciones de Python

## Instalación y ejecución

Desde esta carpeta:

```bash
python -m pip install requests
python test_api_get_posts.py
python test_api_validacion_titulos.py
```

Se necesita conexión a Internet para consultar JSONPlaceholder.

## Alcance

Son ejercicios de formación y práctica de API Testing. Se presentan como scripts ejecutables de Python, no como una suite profesional ni como experiencia laboral en QA.
