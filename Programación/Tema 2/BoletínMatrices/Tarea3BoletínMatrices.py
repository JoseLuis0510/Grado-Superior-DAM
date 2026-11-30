matriz = [[8, 1, 6],
          [3, 5, 7],
          [4, 9, 2]]

def pares (matriz):
    listaPares = []
    for i in range (len(matriz)):
        fila = matriz[i]
        for j in range (len(fila)):
            if fila[j] % 2 == 0:
                listaPares.append(fila[j])
    return listaPares

print (pares(matriz))