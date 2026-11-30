matriz = [[8, 1, 6],
          [3, 5, 7],
          [4, 9, 2]]

def a (matriz):
    numeroFila = int(input("Dime el numero de la fila (0-2):"))
    numeroColumna = int(input("Dime el numero de la columna(0-2):"))
    fila = matriz[numeroFila]
    elemento = fila[numeroColumna]
    return elemento
print(a(matriz))

def b (matriz):
    numeroFila = int(input("Dime el numero de la fila (0-2):"))
    fila = matriz[numeroFila]
    return fila
print(b(matriz))

def c (matriz):
    numeroColumna = int(input("Dime el numero de la columna(0-2):"))
    columna = []
    for i in range (len(matriz)):
        fila = matriz[i]
        columna.append(fila[numeroColumna])
    return columna
print(c(matriz))