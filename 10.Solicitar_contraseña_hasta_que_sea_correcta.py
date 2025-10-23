#10. Escribe un programa que pida al usuario ingresar una contraseña y repita la solicitud mientras la contraseña ingresada sea incorrecta. El programa debe continuar hasta que el usuario ingrese la contraseña correcta. Utiliza una estructura whilepara simular un do while.

contraseña_correcta = "Control12"
contraseña_ingresada = ""

while contraseña_ingresada != contraseña_correcta: #while se usa cuando no sabemos cuantas veces se va a repetir el ciclo 
    contraseña_ingresada = input("Ingrese la contraseña: ") #input se usa para pedir datos al usuario
#!= se usa para diferente de 
print("Contraseña correcta.")
