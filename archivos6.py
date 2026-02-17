#abrimos el archivo en modo agregar "a"
#este modo no borra el contenido, sino agrega al final 
with open("lista.txt", "a") as archivo:
    archivo.write("Mango\n")
    archivo.write("uva\n")
print("Frutas agregadas correctamente")

