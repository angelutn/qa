# API Testing | Python y Requests

Ejercicios prácticos de pruebas de API sobre **JSONPlaceholder**, utilizando Python y la biblioteca `requests`. Los seis scripts fueron ejecutados y aprobados.

## Objetivos

- Enviar solicitudes HTTP GET, HEAD y POST.
- Verificar códigos de estado y encabezados.
- Validar estructura y contenido de respuestas JSON.
- Comprobar cantidades e identificadores.
- Practicar validaciones negativas (recurso inexistente y datos de prueba controlados).

## Ejercicios

### 1. Consulta de publicaciones

Archivo: [`test_api_get_posts.py`](test_api_get_posts.py)

Consulta el endpoint `/posts` y comprueba:

- Código HTTP 200, verificado antes de leer el JSON.
- Cantidad de 100 publicaciones.
- Identificadores de los primeros cinco registros.
- Longitud del título de una publicación.

Usa `timeout=15` y solo imprime `TEST APROBADO` si pasan todas las aserciones.

### 2. Consulta de una publicación por ID

Archivo: [`test_api_get_post_por_id.py`](test_api_get_post_por_id.py)

Consulta `/posts/1` y comprueba el código HTTP 200, la presencia de los campos `userId`, `id`, `title` y `body`, y que el `id` sea 1.

### 3. Publicación inexistente

Archivo: [`test_api_404.py`](test_api_404.py)

Consulta `/posts/9999` y comprueba que la respuesta sea HTTP 404.

### 4. Solicitud HEAD

Archivo: [`test_api_head_posts.py`](test_api_head_posts.py)

Envía una solicitud HEAD a `/posts` y comprueba el código HTTP 200, que la respuesta no tenga cuerpo y que incluya el encabezado `Content-Type`.

### 5. Creación de una publicación

Archivo: [`test_api_post.py`](test_api_post.py)

Envía un POST a `/posts` y comprueba el código HTTP 201, que `title` y `userId` coincidan con los enviados y que la respuesta incluya un `id`.

**Importante:** JSONPlaceholder simula la creación. La publicación no queda guardada en el servidor.

### 6. Simulación de título vacío

Archivo: [`test_api_validacion_titulos.py`](test_api_validacion_titulos.py)

Obtiene publicaciones y modifica **en memoria** el título del registro con índice 6 para simular un dato inválido. Luego recorre los primeros diez registros y comprueba que se detecte exactamente un título vacío.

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
python test_api_get_post_por_id.py
python test_api_404.py
python test_api_head_posts.py
python test_api_post.py
python test_api_validacion_titulos.py
```

Se necesita conexión a Internet para consultar JSONPlaceholder.

## Resultado esperado

Cada script termina con una línea que empieza con `TEST APROBADO`. Si una aserción falla, Python muestra un `AssertionError` con el motivo.

## Alcance

Son ejercicios de formación y práctica de API Testing. Se presentan como scripts ejecutables de Python, no como una suite profesional ni como experiencia laboral en QA.