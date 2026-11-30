matriz = [[8, 1, 6],
          [3, 5, 7],
          [4, 9, 2]]

def suma (matriz):
    suma = 0
    for i in range (len(matriz)):
        fila = matriz[i]
        for j in range (len(fila)):
            suma = suma + fila[j]
    return suma

print (suma(matriz))