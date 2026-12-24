import requests

url = "https://jsonplaceholder.typicode.com/posts"

respuesta = requests.head(url, timeout=15)

print("Código HTTP:", respuesta.status_code)
assert respuesta.status_code == 200, "Se esperaba HTTP 200"

assert respuesta.text == "", "HEAD no debería devolver cuerpo"
assert "content-type" in respuesta.headers, "Falta el encabezado Content-Type"

print("TEST APROBADO: HEAD devolvió 200, sin cuerpo y con Content-Type")