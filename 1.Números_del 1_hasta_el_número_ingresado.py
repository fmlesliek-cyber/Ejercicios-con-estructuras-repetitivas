#1. Escribe un programa que pida al usuario que ingrese un número entero positivo. El programa debe mostrar todos los números del 1 hasta el número ingresado, uno por uno, utilizando un bucle while.

numero = int(input("Ingrese un número entero positivo: "))
contador = 1
# while contador es menor o igual al número ingresado
while contador <= numero: #<= es menor o igual
    print(contador)
    contador += 1 #contador = contador + 1
    
#while se usa cuando no sabemos cuantas veces se va a repetir el ciclo