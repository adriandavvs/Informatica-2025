def ejercicio_1():
    print("ejercicio 1: solicitar nombres de frutas y mostrarlos")
    frutas = []
    for i in range(5):
        fruta = input("ingresa una fruta: ")
        frutas.append(fruta)
    print(frutas)

def ejercicio_2():
    print("ejercicio 2: agregar numeros a una lista existente")
    numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print("lista de numeros original: ", numeros)
    print()
    print("agrega numeros a la lista")
    for i in range(3):
        numero = int(input("ingresa un numero: "))
        numeros.append(numero)
    print(numeros)

def ejercicio_3():
    print("ejercicio 3: insertar numero en posicion especifica")
    numeros = [1, 2, 3, 4, 5, 6]
    print("lista de numeros original: ", numeros)
    pos = int(input("ingresa una posicion: "))
    num = int(input("ingresa un numero: "))
    numeros.insert(pos, num)
    print(numeros)

def ejercicio_4():
    print("ejercicio 4: borrar un nombre especifico de la lista")
    nombres = ["ana", "jose", "marta", "maria"]
    print("lista de nombres original: ", nombres)
    nom = input("ingresa un nombre a borrar: ")
    if nom in nombres:
        nombres.remove(nom)
        print(nombres)
    else:
        print("el nombre ingresado no existe")
        print(nombres)

def ejercicio_5():
    print("ejercicio 5: eliminar numeros desde el final de una lista")
    lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print("lista original: ", lista)
    eliminar = int(input("cuantos elementos quieres eliminar?: "))
    for i in range(eliminar):
        if len(lista) > 0:
            lista.pop()
        else:
            print("la lista esta vacia, no se pueden eliminar mas elementos.")
            break
    print(lista)

def ejercicio_6():
    print("ejercicio 6: vaciar una lista de elementos")
    lista = ["ir a correr", "hacer deberes", "estudiar", "practicar", "comer"]
    print("lista de tareas original: ", lista)
    respuesta = input("desea eliminar la lista de tareas? usa s o n: ")
    if respuesta.lower() == "s":
        lista.clear()
        print(lista)
        print("lista de tareas vaciada")
    else:
        print("no se vacio la lista")
        print(lista)

def ejercicio_7():
    print("ejercicio 7: ordenar una lista de numeros")
    lista = [3, 1, 2, 5, 4, 6, 8, 7, 9, 10, 12, 11, 14, 13]
    print("lista original: ", lista)
    print("quieres ordenar la lista de manera ascendente o descendente?")
    respuesta = input("usa a (ascendente) o d (descendente): ")
    if respuesta.lower() == "a":
        lista.sort()
    elif respuesta.lower() == "d":
        lista.sort(reverse=True)
    else:
        print("no se ordeno la lista")
    print(lista)

def ejercicio_8():
    print("ejercicio 8: crear copia de lista y modificarla")
    palabras = ["zapato", "perro", "papa", "bici", "palabra"]
    print("lista original: ", palabras)
    
    palabrascopia = palabras.copy()
    p = input("agrega una palabra a la copia de la lista: ")
    palabrascopia.append(p)
    print("lista original: ", palabras)
    print("lista copia:", palabrascopia)

def ejercicio_9():
    print("ejercicio 9: invertir el orden de una lista")
    semana = ["lunes", "martes", "miercoles", "jueves", "viernes", "sabado", "domingo"]
    print("lista original: ", semana)
    respuesta = input("quieres invertir el orden de la lista?: s o n: ")
    if respuesta.lower() == "s":
        semana.reverse()
        print(semana)
    else:
        print("el orden de la lista no se ha invertido")
        print(semana)

def ejercicio_10():
    print("ejercicio 10: contar la cantidad de veces que aparece una calificacion")
    notas = [1, 2, 3, 3, 3, 3, 3, 3, 3, 4, 4, 4, 5, 5, 6, 6, 6, 6, 6, 6, 7, 8, 9, 10, 11, 12, 12]
    print("lista de notas: ", notas)
    ingresado = int(input("ingresa la nota que quieras contar: "))

    cantidad = notas.count(ingresado)
    print(cantidad)