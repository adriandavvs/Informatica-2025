import array

def ejercicio_1():
    print("ejercicio 1: mostrar los dias de la semana")
    dias_semana = ["lunes", "martes", "miercoles", "jueves", "viernes", "sabado", "domingo"]
    for dia in dias_semana:
        print(dia)

def ejercicio_2():
    print("ejercicio 2: guardar 5 precios y mostrar el total")
    precios = []
    for i in range(5):
        precio = float(input(f"ingresa el precio {i+1}: "))
        precios.append(precio)
    print(f"el total es: {sum(precios):.2f}")

def ejercicio_3():
    print("ejercicio 3: mostrar los elementos de una lista en orden inverso")
    mi_lista = [10, 20, 30, 40, 50]
    mi_lista.reverse()
    print(mi_lista)

def ejercicio_4():
    print("ejercicio 4: ingresar 4 temperaturas, mostrarlas y calcular el promedio")
    temperaturas = array.array('f')
    for i in range(4):
        temperaturas.append(float(input(f"ingresa la temperatura {i+1}: ")))
    for temp in temperaturas:
        print(f"{temp:.1f}")
    print(f"el promedio es: {sum(temperaturas) / len(temperaturas):.1f}")

def ejercicio_5():
    print("ejercicio 5: contar puntajes que superan un valor ingresado")
    puntajes = [85, 92, 78, 65, 95, 88]
    valor_ingresado = float(input("ingresa un valor para comparar: "))
    contador = 0
    for puntaje in puntajes:
        if puntaje > valor_ingresado:
            contador += 1
    print(f"hay {contador} puntajes que superan el valor ingresado.")

def ejercicio_6():
    print("ejercicio 6: encontrar el valor maximo de una lista y su posicion")
    numeros = [15, 7, 23, 11, 42, 9]
    print(f"el valor maximo es {max(numeros)} y esta en la posicion {numeros.index(max(numeros))}.")

def ejercicio_7():
    print("ejercicio 7: eliminar los valores duplicados de una lista")
    lista_con_duplicados = [1, 2, 2, 3, 4, 4, 5, 1]
    lista_sin_duplicados = list(set(lista_con_duplicados))
    print(lista_sin_duplicados)

def ejercicio_8():
    print("ejercicio 8: mostrar valores de sensores entre 10 y 100")
    valores_sensores = array.array('f', [5.0, 12.5, 98.7, 105.2, 75.1, 8.9])
    for valor in valores_sensores:
        if 10 <= valor <= 100:
            print(f"{valor:.1f}")

def ejercicio_9():
    print("ejercicio 9: comparar dos listas de nombres y mostrar los comunes")
    lista_nombres1 = ["ana", "juan", "pedro", "maria"]
    lista_nombres2 = ["pedro", "luis", "ana", "carlos"]
    nombres_comunes = list(set(lista_nombres1) & set(lista_nombres2))
    print(f"nombres que aparecen en ambas listas: {nombres_comunes}")

def ejercicio_10():
    print("ejercicio 10: menu interactivo para gestionar una lista")
    mi_lista_menu = []
    while True:
        print("\n--- menu de lista ---")
        print("a. agregar valor")
        print("b. eliminar valor")
        print("c. ver elementos")
        print("d. salir")
        opcion = input("seleccione una opcion: ").lower()

        if opcion == 'a':
            mi_lista_menu.append(input("ingrese el valor a agregar: "))
        elif opcion == 'b':
            valor = input("ingrese el valor a eliminar: ")
            if valor in mi_lista_menu:
                mi_lista_menu.remove(valor)
            else:
                print("el valor no se encuentra en la lista.")
        elif opcion == 'c':
            print("elementos:", mi_lista_menu)
        elif opcion == 'd':
            print("saliendo del programa.")
            break
        else:
            print("opcion no valida.")