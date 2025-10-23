#4. Escribe un programa que calcule la suma de todos los números enteros del 1 al 100 utilizando un bucle for.

suma = 0
for i in range(1, 101): #for se usa cuando sabemos cuantas veces se va a repetir el ciclo
    suma += i

print("La suma de los números del 1 al 100 es:", suma)

#range se usa para generar una secuencia de números
#in se usa para iterar sobre una secuencia (como una lista, una tupla, un diccionario, un conjunto o una cadena de caracteres)