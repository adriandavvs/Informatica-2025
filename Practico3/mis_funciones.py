def ejercicio_1():
    print("ejercicio 1: numeros del 1 al 10")
    for i in range(1, 11):
        print(i)

def ejercicio_2():
    print("ejercicio 2: numeros del 10 al 1")
    for i in range(10, 0, -1):
        print(i)

def ejercicio_3():
    print("ejercicio 3: tablas de multiplicar del 1 al 5")
    for tabla in range(1, 6):
        print(f"tabla del {tabla}")
        for i in range(1, 11):
            print(f"{tabla} x {i} = {tabla * i}")

def ejercicio_4():
    print("ejercicio 4: suma hasta numero")
    numero_limite = int(input("pone un numero entero: "))
    suma = 0
    contador = 1
    while contador <= numero_limite:
        suma += contador
        contador += 1
    print(f"la suma de los numeros del 1 al {numero_limite} es: {suma}")

def ejercicio_5():
    print("ejercicio 5: suma de los numeros del 1 al 100")
    suma_total = sum(range(1, 101))
    print(f"la suma es: {suma_total}")

def ejercicio_6():
    print("ejercicio 6: letras de una palabra")
    palabra = input("ingresa una palabra: ")
    for letra in palabra:
        print(letra)

def ejercicio_7():
    print("ejercicio 7: contar divisibles entre 3")
    contador_divisibles = 0
    for i in range(1, 101):
        if i % 3 == 0:
            contador_divisibles += 1
    print(f"hay {contador_divisibles} numeros divisibles")

def ejercicio_8():
    print("ejercicio 8: multiplos de un numero")
    numero_base = int(input("ingresa un numero: "))
    print(f"los multiplos de {numero_base} entre 1 y 100 son:")
    for i in range(1, 101):
        if i % numero_base == 0:
            print(i, end=" ")
    print()

def ejercicio_9():
    print("ejercicio 9: primeros 10 numeros impares")
    for i in range(10):
        impar = 2 * i + 1
        print(impar)

def ejercicio_10():
    print("ejercicio 10: repetir hasta que el numero sea mayor que 10")
    while True:
        numero = int(input("ingresa un numero: "))
        if numero > 10:
            print(f"{numero} es mayor que 10")
            break
        else:
            print(f"{numero} intentalo de nuevo")

def ejercicio_11():
    print("ejercicio 11: suma de impares del 1 al 50")
    suma_impares = 0
    for i in range(1, 51, 2):
        suma_impares += i
    print(f"la suma de los numeros impares entre 1 y 50 es: {suma_impares}")

def ejercicio_12():
    print("ejercicio 12: imprimir phyton 5 veces")
    for _ in range(5):
        print("phyton", end=" ")
    print()

def ejercicio_13():
    print("ejercicio 13: factorial")
    numero_fact = int(input("ingresa un numero para calcular su factorial: "))
    factorial = 1
    if numero_fact < 0:
        print("el factorial no esta definido para numeros negativos")
    else:
        for i in range(1, numero_fact + 1):
            factorial *= i
        print(f"el factorial de {numero_fact} es {factorial}")

def ejercicio_14():
    print("ejercicio 14: contar cuantas veces aparece el digito 7")
    contador_sietes = 0
    for i in range(1, 101):
        contador_sietes += str(i).count('7')
    print(f"el digito 7 aparece {contador_sietes} veces entre 1 y 100")

def ejercicio_15():
    print("ejercicio 15: sumar numeros de una lista ingresada")
    entrada_usuario = input("ingresa una lista de numeros separados por comas (ej: 5,10,3): ")
    numeros_str = entrada_usuario.split(',')
    suma_lista = 0
    for num_str in numeros_str:
        suma_lista += float(num_str.strip())
    print(f"la suma de los numeros ingresados es: {suma_lista}")

def ejercicio_16():
    print("ejercicio 16: numeros del 1 al 10 multiplicados por 2")
    for i in range(1, 11):
        print(f"{i} x 2 = {i * 2}")