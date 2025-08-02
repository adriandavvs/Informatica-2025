def ejercicio_1():
    print("ejercicio 1: mostrar la matriz traspuesta")
    matriz = [[20,40,60,80],
              [10,30,50,70],
              [90,70,50,60],
              [80,90,20,50]]    
    print(matriz)
    for fila in range(len(matriz)):
        for columna in range(len(matriz[0])):
            print(matriz[columna][fila], end=" ")
        print()

def ejercicio_2():
    print("ejercicio 2: calcular y mostrar la suma de cada fila")
    matriz = [[20,40,60,80],
              [10,30,50,70],
              [90,70,50,60],
              [80,90,20,50]]
    print(matriz)
    for fila in range(len(matriz)):
        suma = 0
        for columna in range(len(matriz[0])):
            suma += matriz[fila][columna]
        print(f"la suma de la fila {fila + 1} es: {suma}")
    
def ejercicio_3():
    print("ejercicio 3: calcular y mostrar la suma de cada columna")
    matriz = [[20,40,60,80],
              [10,30,50,70],
              [90,70,50,60],
              [80,90,20,50]]
    print(matriz)
    for columna in range(len(matriz[0])):
        suma = 0
        for fila in range(len(matriz)):
            suma += matriz[fila][columna]
        print(f"la suma de la columna {columna + 1} es: {suma}")
    
def ejercicio_4():
    print("ejercicio 4: encontrar y mostrar el mayor elemento de la matriz")
    matriz = [[20,40,60,80],
              [10,30,50,70],
              [90,70,50,60],
              [80,90,20,50]]    
    print(matriz)
    mayor_elemento = matriz[0][0]
    for fila in range(len(matriz)):
      for columna in range(len(matriz[0])):
        if matriz[fila][columna] > mayor_elemento:
          mayor_elemento = matriz[fila][columna]
    print(f"el mayor elemento de la matriz es: {mayor_elemento}")

def ejercicio_5():
    print("ejercicio 5: encontrar y mostrar el menor elemento de la matriz")
    matriz = [[20,40,60,80],
              [10,30,50,70],
              [90,70,50,60],
              [80,90,20,50]]    
    print(matriz)
    menor_elemento = matriz[0][0]
    for fila in range(len(matriz)):
      for columna in range(len(matriz[0])):
        if matriz[fila][columna] < menor_elemento:
          menor_elemento = matriz[fila][columna]
    print(f"el menor elemento de la matriz es: {menor_elemento}")

def ejercicio_6():
    print("ejercicio 6: crear una nueva matriz donde cada elemento sea el doble del original")
    matriz = [[20,40,60,80],
              [10,30,50,70],
              [90,70,50,60],
              [80,90,20,50]]    
    print(matriz)
    matriz_doble = []
    for fila_idx in range(len(matriz)):
        nueva_fila = []
        for columna_idx in range(len(matriz[0])):
            nueva_fila.append(matriz[fila_idx][columna_idx] * 2)
        matriz_doble.append(nueva_fila)
    print(matriz_doble)

def ejercicio_7():
    print("ejercicio 7: contar cuantos numeros pares hay en la matriz")
    matriz = [[20,40,60,80],
              [10,30,50,70],
              [90,70,50,60],
              [80,90,20,50]]
    contador = 0
    print(matriz)
    for fila in range(len(matriz)):
      for columna in range(len(matriz[0])):
        if matriz[fila][columna] % 2 == 0:
          contador += 1
    print("la cantidad de numeros pares en tu lista es de",contador)

def ejercicio_8():
    print("ejercicio 8: intercambiar la primera fila con la ultima y mostrar la nueva matriz")
    matriz = [[20,40,60,80],
              [10,30,50,70],
              [90,70,50,60],
              [80,90,20,50]]
    print(matriz)
    matriz[0], matriz[-1] = matriz[-1], matriz[0]
    print(matriz)

def ejercicio_9():
    print("ejercicio 9: mostrar todos los elementos mayores a 20")
    matriz = [[20,40,60,80],
              [10,30,50,70],
              [90,70,50,60],
              [80,90,20,50]]
    print(matriz)
    for fila in range(len(matriz)):
      for columna in range(len(matriz[0])):
        if matriz[fila][columna] >= 20:
          print(matriz[fila][columna])

def ejercicio_10():
    print("ejercicio 10: calcular y mostrar la suma de la diagonal principal y la diagonal secundaria")
    matriz = [[20,40,60,80],
              [10,30,50,70],
              [90,70,50,60],
              [80,90,20,50]]
    suma_principal = 0
    suma_secundaria = 0
    for i in range(len(matriz)):
      suma_principal += matriz[i][i]
    print("la suma de la diagonal principal es de:",suma_principal)
    n = len(matriz)
    for i in range(n):
      suma_secundaria += matriz[i][n - 1 - i]
    print("la suma de la diagonal secundaria es de:",suma_secundaria)