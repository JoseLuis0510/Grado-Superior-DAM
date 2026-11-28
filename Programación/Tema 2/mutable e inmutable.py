#Valor:
def calculaMayorQueNum (lista, num):
    #Devuelve lista de numeros que son mayores que numero
    listaSalida = []
    for elemento in lista:
        if elemento > num:
            listaSalida.append(elemento)
    return listaSalida

listaSalida = calculaMayorQueNum([1, 3, 4, 5, 6, 7, 8,], 4)
print(listaSalida)


#Referencia:
def calculaMayorQueNum (lista, num):
    #Devuelve lista de numeros que son mayores que numero
    listaSalida = []
    for elemento in lista:
        if elemento > num:
            listaSalida.append(elemento)
    lista.append(99) #si que cambia
    num = 100 #no cambia
    return listaSalida

lista = [1, 3, 4, 5, 6, 7, 8,] #mutable
numero = 4 #inmutable
listaSalida = calculaMayorQueNum(lista, numero)
print(lista)
print(numero)
print(listaSalida)

#preguntar el proximo dia