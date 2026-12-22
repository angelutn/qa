import requests

url = "https://jsonplaceholder.typicode.com/posts"

respuesta = requests.get(url, timeout=15)

print("Código HTTP:", respuesta.status_code)
assert respuesta.status_code == 200, "La API no respondió con HTTP 200"

datos = respuesta.json()
assert isinstance(datos, list), "La respuesta debe ser una lista"
assert len(datos) >= 10, "La respuesta no contiene diez publicaciones"

# Simulación local de un dato inválido: no modifica el servidor.
datos[6]["title"] = ""

titulos_vacios = 0

for publicacion in datos[:10]:
    titulo = publicacion.get("title")

    if isinstance(titulo, str) and titulo.strip():
        print("Título correcto:", titulo)
    else:
        print("El título falta o está vacío")
        print("ID de la publicación:", publicacion.get("id"))
        titulos_vacios += 1

print("Total de títulos vacíos:", titulos_vacios)

# Se espera detectar exactamente el dato vacío introducido en memoria.
assert titulos_vacios == 1, (
    f"Se esperaba detectar 1 título vacío y se detectaron {titulos_vacios}"
)

print("TEST APROBADO: se detectó el título vacío simulado")
