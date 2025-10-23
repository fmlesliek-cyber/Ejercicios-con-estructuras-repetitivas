#8. Escribe un programa que imprima la serie de Fibonacci hasta el enésimo término, donde el valor de n lo ingresa el usuario, utilizando un bucle for.

n = int(input("Ingrese el valor de n para la serie de Fibonacci: "))
a, b = 0, 1

for _ in range(n): #for se usa cuando sabemos cuantas veces se va a repetir el ciclo
    print(a) #in se usa para iterar sobre una secuencia (como una lista, una tupla, un diccionario, un conjunto o una cadena de caracteres)
    a, b = b, a + b

#n es el número de términos que se desean generar en la serie de Fibonacci
#_ se usa como variable temporal cuando no necesitamos usar su valor