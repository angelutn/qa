import requests

url = "https://jsonplaceholder.typicode.com/posts/9999"

respuesta = requests.get(url, timeout=15)

print("Código HTTP:", respuesta.status_code)
assert respuesta.status_code == 404, "Se esperaba HTTP 404 para un post inexistente"

print("TEST APROBADO: el post inexistente devolvió 404")
