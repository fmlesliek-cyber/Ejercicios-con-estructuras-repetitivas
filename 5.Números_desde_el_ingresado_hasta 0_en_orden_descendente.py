#5. Escribe un programa que pida al usuario un número entero y luego imprima todos los números desde ese número hasta el 0 en orden descendente utilizando un bucle while.

numero = int(input("Ingrese un número entero: "))

while numero >= 0: #>= se usa para mayor o igual
    print(numero)
    numero -= 1 #-= se usa para restar y asignar
