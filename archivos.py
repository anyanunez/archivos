#pedir los daros al usuario 
nombre=input("Escriba su nombre:")
edad=input("Escriba su edad:")
carrera=input("¿Qué carrera vas a estudiar?:")

#escribir los datos en el archivo .txt
archivo=open("Alumnos.txt","w")
archivo.write("Nombre:"+ nombre + "\n")
archivo.write("Edad:" + edad + "\n")
archivo.write("Carera:" + carrera + "\n")

#cerrrar el archivo .txt
archivo.close()