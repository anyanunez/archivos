with open("logo.jpeg", "rb") as image:
    contenido_imagen=image.read()
print(contenido_imagen[1])
print(bin(contenido_imagen[1]))
