#7. Escribe un programa que pida al usuario un número entero positivo y luego imprima todos los números impares desde 1 hasta el número ingresado utilizando un bucle while.

numero = int(input("Ingrese un número entero positivo: "))
contador = 1

while contador <= numero:
    if contador % 2 != 0:
        print(contador)
    contador += 1

#if se usa para tomar decisiones basadas en condiciones
#% es el operador módulo que devuelve el resto de la división
#!= es el operador de desigualdad que verifica si dos valores son diferentes