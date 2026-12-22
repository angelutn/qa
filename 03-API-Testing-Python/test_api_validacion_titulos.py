import requests

url = "https://jsonplaceholder.typicode.com/posts"

respuesta = requests.get(url)

print("Código HTTP:", respuesta.status_code)

assert respuesta.status_code == 200

datos = respuesta.json()
datos[6]["title"] = ""

titulos_vacios = 0

for publicacion in datos[:10]:

    if "title" in publicacion and publicacion["title"] != "":
        print("Título correcto:", publicacion["title"])

    else:
        print("El título falta o está vacío")
        print("ID de la publicación:", publicacion["id"])
        titulos_vacios += 1

print("Total de títulos vacíos:", titulos_vacios)
