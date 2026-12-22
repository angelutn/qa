# API Testing con Python

Ejercicios de práctica de pruebas de API utilizando Python, la biblioteca `requests` y la API pública JSONPlaceholder.

## Objetivos

- Realizar solicitudes HTTP GET.
- Verificar códigos de estado HTTP.
- Validar la estructura y el contenido de respuestas JSON.
- Comprobar cantidades e identificadores de registros.
- Detectar campos ausentes o vacíos mediante una validación negativa.

## Ejercicios

### 1. Consulta y validaciones de publicaciones

Archivo: `test_api_get_posts.py`

Realiza una solicitud GET al endpoint `/posts` y comprueba:

- Código de respuesta HTTP 200.
- Recepción de 100 publicaciones.
- Identificadores esperados en las primeras cinco publicaciones.
- Longitud mínima del título de una publicación.

### 2. Validación de títulos vacíos

Archivo: `test_api_validacion_titulos.py`

Realiza una solicitud GET y recorre las primeras diez publicaciones para detectar títulos vacíos.

**Aclaración sobre el alcance:** el ejercicio modifica intencionalmente el título del registro con índice 6 en la respuesta recibida (`datos[6]["title"] = ""`). Esto simula un dato inválido para practicar la validación. No demuestra que JSONPlaceholder entregue realmente ese título vacío ni modifica los datos del servidor.

## Tecnologías

- Python
- Requests
- HTTP / REST
- JSON
- Aserciones (`assert`)

## Ejecución

Instalar la dependencia:

```bash
python -m pip install requests
```

Ejecutar cada ejercicio desde esta carpeta:

```bash
python test_api_get_posts.py
python test_api_validacion_titulos.py
```

Se requiere conexión a Internet para consultar JSONPlaceholder.

## Alcance

Estos archivos corresponden a ejercicios de formación y práctica de API Testing. No representan experiencia laboral ni una suite profesional de automatización.
