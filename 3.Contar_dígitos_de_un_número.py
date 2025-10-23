#3. Escribe un programa que pida al usuario un número entero positivo. El programa debe contar cuántos dígitos tiene el número utilizando un bucle while.

numero = int(input("Ingrese un número entero positivo: "))
contador_digitos = 0

while numero > 0: #while se usa cuando no sabemos cuantas veces se va a repetir el ciclo
    numero //= 10 # //  se usa para la división entera
    contador_digitos += 1 #+= se usa para incrementar el valor de una variable

print("Cantidad de dígitos:", contador_digitos)
