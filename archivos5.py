#creamos el archivo lista.txt en modo escritura 
with open("lista.txt", "w") as archivo:
    #escribimos una lista de frutas 
    archivo.write("Fresa\n")
    archivo.write("Pera\n")
    archivo.write("Manzana\n")
    #mensaje para el usuario
print("Lista de frutas guardada")

