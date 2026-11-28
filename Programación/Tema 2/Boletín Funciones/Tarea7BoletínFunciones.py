from Tarea6BoletínFunciones import calcularMax

def calcularMin (listaNumeros):
    minimo = listaNumeros[0]
    for i in range (len(listaNumeros)):
        if listaNumeros[i] < minimo:
            minimo = listaNumeros[i]
    return minimo

def calcularMaxMin (listaNumeros):
    maximo = calcularMax (listaNumeros)
    minimo = calcularMin (listaNumeros)
    return [maximo, minimo]

listaPedida = []
resultado = []
for i in range (10):
    numero = int(input("Dime un nº:"))
    listaPedida.append(numero)
resultado = calcularMaxMin(listaPedida)

print("El máximo y minimo es:", resultado)
