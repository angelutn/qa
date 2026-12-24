import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

respuesta = requests.get(url, timeout=15)

print("Código HTTP:", respuesta.status_code)
assert respuesta.status_code == 200, "Se esperaba HTTP 200"

datos = respuesta.json()

for campo in ["userId", "id", "title", "body"]:
    assert campo in datos, f"Falta el campo {campo}"

assert datos["id"] == 1, "Se esperaba el post con id 1"

print("TEST APROBADO: el post 1 existe y tiene todos sus campos")