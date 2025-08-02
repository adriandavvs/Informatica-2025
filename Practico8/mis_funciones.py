def ejercicio_1():
    print("ejercicio 1: saludo personalizado")
    def saludo(nombre):
        print(f"hola {nombre}")
    nombre_usuario = input("ingresa tu nombre: ")
    saludo(nombre_usuario)

def ejercicio_2():
    print("ejercicio 2: calcular el area de un triangulo")
    def areatriangulo(base,altura):
        return (base*altura)/2
    base_triangulo = float(input("ingresa la base del triangulo: "))
    altura_triangulo = float(input("ingresa la altura del triangulo: "))
    print(areatriangulo(base_triangulo,altura_triangulo))

def ejercicio_3():
    print("ejercicio 3: es par o impar")
    def par_o_impar(numero):
        if numero % 2 == 0:
            return "true"
        else:
            return "false"
    numero_a_evaluar = int(input("ingresa un numero entero para saber si es par o impar: "))
    print(par_o_impar(numero_a_evaluar))

def ejercicio_4():
    print("ejercicio 4: conversor de grados celsius a fahrenheit")
    def conversor(celcius):
        return (9/5) * celcius + 32
    grados_celcius = float(input("ingresa la temperatura en grados celsius: "))
    print(conversor(grados_celcius))

def ejercicio_5():
    print("ejercicio 5: tabla de multiplicar con funcion")
    def tablademultiplicar(j):
        for x in range(11):
            print(f"{j} x {x} = {j*x}")
    numero_tabla = int(input("ingresa un numero para ver su tabla de multiplicar: "))
    tablademultiplicar(numero_tabla)

def ejercicio_6():
    print("ejercicio 6: contador de vocales, en una palabra")
    def esvocal(vocal):
        if vocal in "aeiouaeiou":
            return True
        return False

    def contadorvocales(palabra):
        contador = 0
        for letra in palabra:
            if esvocal(letra):
                contador += 1
        return contador
    palabra_a_contar = input("ingresa una palabra para contar sus vocales: ")
    print(contadorvocales(palabra_a_contar))

def ejercicio_7():
    print("ejercicio 7: numero primo")
    def es_primo(n):
        if n < 2:
            return False
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False
        return True
    numero_primo = int(input("ingresa un numero para saber si es primo: "))
    print(es_primo(numero_primo))

def ejercicio_8():
    print("ejercicio 8: calculadora simple")
    def calculadora():
        print("==calculadora simple==")
        print("1. sumar")
        print("2. restar")
        print("3. multiplicar")
        print("4. dividir")
        print("5. salir")
        opcion = int(input("¿que opcion quieres realizar primero?: "))
        if opcion == 1:
            print("suma")
            num1 = float(input("ingresa el primer numero: "))
            num2 = float(input("ingresa el segundo numero: "))
            print("el resultado de la suma es: ", num1 + num2)
        elif opcion == 2:
            print("restar")
            num1 = float(input("ingresa el primer numero: "))
            num2 = float(input("ingresa el segundo numero: "))
            print("el resultado de la resta es: ", num1 - num2)
        elif opcion == 3:
            print("multiplicar")
            num1 = float(input("ingresa el primer numero: "))
            num2 = float(input("ingresa el segundo numero: "))
            print("el resultado de la multiplicacion es: ", num1 * num2)
        elif opcion == 4:
            print("dividir")
            num1 = float(input("ingresa el primer numero: "))
            num2 = float(input("ingresa el segundo numero: "))
            print("el resultado de la division es: ", num1 / num2)
        elif opcion == 5:
            print("gracias por usar la calculadora")
        else:
            print("opcion invalida")
    calculadora()

def ejercicio_9():
    print("ejercicio 9: lista de numeros pares")
    def guardado_de_numeros():
        lista = []
        while True:
            entrada = input("pon '.' e ingresa un numero, para terminar vuelve a poner '.': ")
            if entrada == '.':
                break
            entrada = int(entrada)
            lista.append(entrada)
        return lista

    def numeros_pares():
        lista = guardado_de_numeros()
        lista_pares = []
        for i in lista:
            if i % 2 == 0:
                lista_pares.append(i)
        return lista_pares
    print(numeros_pares())

def ejercicio_10():
    print("ejercicio 10: menu modular para operaciones de cadenas de texto")
    def contar_caracteres(cadena):
        return len(cadena)
    def convertir_mayusculas(cadena):
        return cadena.upper()
    def convertir_minusculas(cadena):
        return cadena.lower()
    def invertir_cadena(cadena):
        return cadena[::-1]
    
    cadena_original = input("ingresa una cadena de texto para las operaciones: ")
    print(f"cantidad de caracteres: {contar_caracteres(cadena_original)}")
    print(f"en mayusculas: {convertir_mayusculas(cadena_original)}")
    print(f"en minusculas: {convertir_minusculas(cadena_original)}")
    print(f"cadena invertida: {invertir_cadena(cadena_original)}")