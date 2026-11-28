def calcularMax (listaNumeros):
    maximo = listaNumeros[0]
    for i in range (len(listaNumeros)):
        if listaNumeros[i] > maximo:
            maximo = listaNumeros[i]
    return maximo

#listaPedida = []
#for i in range (10):
    numero = int(input("Dime un nº:"))
    listaPedida.append(numero)
#resultado = calcularMax(listaPedida)

#print("El máximo es:", resultado)