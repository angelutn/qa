import requests

url = "https://jsonplaceholder.typicode.com/posts"

nuevo_post = {
    "title": "Post de prueba QA",
    "body": "Contenido de prueba",
    "userId": 1,
}

respuesta = requests.post(url, json=nuevo_post, timeout=15)

print("Código HTTP:", respuesta.status_code)
assert respuesta.status_code == 201, "Se esperaba HTTP 201 al crear el post"

datos = respuesta.json()
print("Respuesta:", datos)

assert datos["title"] == nuevo_post["title"], "El título devuelto no coincide"
assert datos["userId"] == nuevo_post["userId"], "El userId devuelto no coincide"
assert "id" in datos, "La respuesta debe incluir un id"

print("TEST APROBADO: el POST devolvió 201 y los datos enviados")
