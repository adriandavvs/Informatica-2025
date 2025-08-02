import random

def ejercicio_1():
    print("ejercicio 1: numeros pares del 1 al 50")
    for numero in range(2, 51, 2):
        print(numero, end=" ")
    print()

def ejercicio_2():
    print("ejercicio 2: numeros cero al 20 de dos en dos:")
    contador = 0
    while contador <= 20:
        print(contador, end=" ")
        contador += 2
    print()

def ejercicio_3():
    print("ejercicio 3: cuenta regresiva 15 hasta 0")
    for i in range(15, -1, -1):
        print(i, end=" ")
    print()

def ejercicio_4():
    print("ejercicio 4: cuantos digitos tiene tu numero")
    numero_str = input("ingresa un numero: ")
    numero = abs(int(numero_str))
    if numero == 0:
        digitos = 1
    else:
        digitos = 0
        while numero > 0:
            numero //= 10
            digitos += 1
    print(f"tiene {digitos} digitos")

def ejercicio_5():
    print("ejercicio 5: cuadrados de los numeros del 1 al 10")
    for i in range(1, 11):
        print(f"el cuadrado de {i} es {i ** 2}")

def ejercicio_6():
    print("ejercicio 6: debes adivinar un numero secreto entre 1 y 10")
    numero_secreto = 1
    intentos = 0
    while True:
        intentos += 1
        suposicion = int(input("adivina el numero secreto entre 1 y 10: "))
        if suposicion == numero_secreto:
            print(f"adivinaste en {intentos} intentos")
            break
        else:
            print("incorrecto, sigue intentando")

def ejercicio_7():
    print("ejercicio 7: secuencia de cuadrados")
    for i in range(1, 11):
        print(i ** 2, end=", ")
    print("...")

def ejercicio_8():
    print("ejercicio 8: contar cuantas veces aparece la letra a")
    frase = input("ingresa una frase: ")
    contador_a = 0
    for letra in frase:
        if letra.lower() == 'a':
            contador_a += 1
    print(f"la letra 'a' aparece {contador_a} veces.")

def ejercicio_9():
    print("ejercicio 9: pedir numero hasta que sea divisible por 5")
    while True:
        numero = int(input("ingresa un numero: "))
        if numero % 5 == 0:
            print(f"{numero} es divisible por 5. fin.")
            break
        else:
            print("no es divisible por 5. intentalo de nuevo.")

def ejercicio_10():
    print("ejercicio 10: imprimir una escalera de asteriscos")
    altura = int(input("ingresa la altura de la escalera: "))
    for i in range(1, altura + 1):
        print("*" * i)

def ejercicio_11():
    print("ejercicio 11: simulacion de menu")
    while True:
        print("\n--- menu ---")
        print("a. alta")
        print("b. baja")
        print("c. modificaciones")
        print("d. salir")
        opcion = input("selecciona una opcion: ").lower()

        if opcion == 'a':
            print("opcion alta seleccionada.")
        elif opcion == 'b':
            print("opcion baja seleccionada.")
        elif opcion == 'c':
            print("opcion modificaciones seleccionada.")
        elif opcion == 'd':
            print("saliendo del programa.")
            break
        else:
            print("opcion no valida. intentalo de nuevo.")

def ejercicio_12():
    print("ejercicio 12: simulacion de cuenta bancaria")
    saldo = 1000.0
    while True:
        print(f"\nsaldo actual: {saldo:.2f}")
        print("1. depositar")
        print("2. retirar")
        print("3. salir")
        opcion = input("selecciona una opcion: ")

        if opcion == '1':
            monto = float(input("ingresa monto a depositar: "))
            saldo += monto
            print("deposito realizado.")
        elif opcion == '2':
            monto = float(input("ingresa monto a retirar: "))
            if monto <= saldo:
                saldo -= monto
                print("retiro realizado.")
            else:
                print("saldo insuficiente.")
        elif opcion == '3':
            print("saliendo de la cuenta bancaria.")
            break
        else:
            print("opcion no valida. intentalo de nuevo.")

def ejercicio_13():
    print("ejercicio 13: juego de numero secreto")
    numero_secreto_juego = random.randint(1, 20)
    intentos_juego = 0
    while True:
        intentos_juego += 1
        suposicion_juego = int(input("adivina el numero (entre 1 y 20): "))
        if suposicion_juego == numero_secreto_juego:
            print(f"felicitaciones! adivinaste el numero {numero_secreto_juego} en {intentos_juego} intentos.")
            break
        elif suposicion_juego < numero_secreto_juego:
            print("demasiado bajo. intentalo de nuevo.")
        else:
            print("demasiado alto. intentalo de nuevo.")