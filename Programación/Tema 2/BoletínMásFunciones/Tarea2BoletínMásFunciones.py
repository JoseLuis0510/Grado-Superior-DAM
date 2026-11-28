matriz = [[8, 1, 6], 
          [3, 5, 7], 
          [4, 9, 2]]

def imprimirSublistas (listaMatriz):
    for i in range(len(listaMatriz)):
        print(listaMatriz[i])
imprimirSublistas(matriz)

print("=================")


def imprimirSublistasInverso (listaMatriz):
    for i in range(len(listaMatriz)-1,-1,-1):
        print(listaMatriz[i])
imprimirSublistasInverso(matriz)

print("=================")

def imprimitSublistasOrdenAlReves (listaMatriz):
    for i in range(len(listaMatriz)):
        fila = listaMatriz[i]
        sublista = []
        for j in range(len(fila)-1,-1,-1):
            valor = fila[j]
            sublista.append(valor)
        print(sublista)
imprimitSublistasOrdenAlReves(matriz)

print("=================")

