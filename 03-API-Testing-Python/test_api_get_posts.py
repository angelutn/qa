import requests

url = "https://jsonplaceholder.typicode.com/posts"

respuesta = requests.get(url, timeout=15)

print("Código HTTP:", respuesta.status_code)
assert respuesta.status_code == 200, "Se esperaba HTTP 200"

datos = respuesta.json()

for publicacion in datos[:5]:
    print("ID:", publicacion["id"])
    print("Título:", publicacion["title"])
    print("----------------")

print("Cantidad de publicaciones:", len(datos))

assert len(datos) == 100, "Se esperaban 100 publicaciones"

for posicion in range(5):
    assert datos[posicion]["id"] == posicion + 1, (
        f"Se esperaba el id {posicion + 1} en la posición {posicion}"
    )

assert len(datos[9]["title"]) > 4, "El título de la publicación 10 es muy corto"

print("TEST APROBADO: 200, 100 publicaciones, primeros cinco IDs correctos y título válido")