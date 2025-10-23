#9. Escribe un programa que pida al usuario un número y luego calcule su factorial utilizando un bucle while. El factorial de un número n es el producto de todos los números enteros desde 1 hasta n.

numero = int(input("Ingrese un número entero: "))
factorial = 1
contador = 1

while contador <= numero: #while se usa cuando no sabemos cuantas veces se va a repetir el ciclo
    factorial *= contador #*= se usa para multiplicar y asignar
    contador += 1 #+= se usa para incrementar el valor de una variable

print("El factorial de", numero, "es:", factorial)
#<= se usa para menor o igual
