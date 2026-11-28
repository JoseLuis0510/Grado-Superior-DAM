def imprimirSublistasInverso (listaMatriz):
    lista = []
    for i in range(len(listaMatriz)-1,-1,-1):
        lista.append(listaMatriz[i])
    return lista

def imprimitSublistasOrdenAlReves (listaMatriz):
    lista = []
    for i in range(len(listaMatriz)):
        fila = listaMatriz[i]
        sublista = []
        for j in range(len(fila)-1,-1,-1):
            valor = fila[j]
            sublista.append(valor)
        lista.append(sublista)
    return lista

lista = [ ['a','b','c'],  ['d','e','f'], ['g','h','i']]

def imprimeMatrizInvertida (lista):
    resultado1 = imprimirSublistasInverso(lista)
    resultadoFinal = imprimitSublistasOrdenAlReves(resultado1)
    return resultadoFinal
print(imprimeMatrizInvertida(lista))