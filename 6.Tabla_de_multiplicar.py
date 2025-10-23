#6. Escribe un programa que imprima la tabla de multiplicar de un número dado por el usuario, desde el 1 hasta el 10, utilizando un bucle for.

numero = int(input("Ingrese un número para mostrar su tabla de multiplicar: "))

for i in range(1, 11): #in se usa para iterar sobre una secuencia (como una lista, una tupla, un diccionario, un conjunto o una cadena de caracteres)
    print(f"{numero} x {i} = {numero * i}")
    #f se usa para formatear cadenas de texto de manera más sencilla
    #{} se usa para insertar variables o expresiones dentro de una cadena de texto
    
