#Abrimos o creamos el archivo mensaje.txt en modo escritura "w"
#Si el archivo no existe, se crea 
#archivo=open("mensaje.txt", "w")
with open("mensaje.txt", "w") as archivo:
    #escribimos el texto para el mensaje
    archivo.write("Happy Valentine's")
    #con with el archivo se cierra atuomaticamente
print("Archivo creado y mensaje enviado")
