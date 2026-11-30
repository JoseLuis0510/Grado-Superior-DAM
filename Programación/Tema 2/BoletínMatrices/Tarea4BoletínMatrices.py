matriz = [[8, 1, 6],
          [3, 5, 7],
          [4, 9, 2]]

def sumaFila (matriz):
    suma = 0
    numeroFila = int(input("Dime el numero de la fila (0-2):"))
    fila = matriz[numeroFila]
    for i in range (len(fila)):
        suma = suma + fila[i]
    return suma

print (sumaFila(matriz))