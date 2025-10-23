#2. Escribe un programa que imprima los números pares entre 1 y 20 (inclusive) utilizando un bucle for.

for i in range(1, 21): #range se usa para generar una secuencia de números
    if i % 2 == 0:  #% es el operador módulo que devuelve el resto de la división
        print(i)
        
        #for se usa cuando sabemos cuantas veces se va a repetir el ciclo
        #if es una estructura condicional que se usa para tomar decisiones
