import requests

url = "https://jsonplaceholder.typicode.com/posts"

respuesta = requests.get(url)

print("Código HTTP:", respuesta.status_code)
print(respuesta.json())

datos = respuesta.json()

for publicacion in datos[:5]:
    print("ID:", publicacion["id"])
    print("Título:", publicacion["title"])
    print("----------------")

print("Cantidad de publicaciones:", len(datos))

assert respuesta.status_code == 200
assert len(datos) == 100

print("TEST APROBADO")

assert datos[0]["id"] == 1
assert datos[1]["id"] == 2
assert datos[2]["id"] == 3
assert datos[3]["id"] == 4
assert datos[4]["id"] == 5

print("Las primeras cinco publicaciones son correctas")

assert len(datos[9]["title"]) > 4
