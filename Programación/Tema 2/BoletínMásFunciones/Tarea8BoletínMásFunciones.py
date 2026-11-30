def cargaLista():
    lista = []
    n = int(input("Dime un nº de veces:"))
    for i in range (n):
        numero = int(input("Dime el numero para meter en la lista:"))
        lista.append(numero)
    return lista

def printLeeOpcMenu():
    print("A. Devuelve la media")
    print("B. Devuelve cuántos son pares.")
    print("C. Devuelve cuántos son negativos")
    print("D. Devuelve la suma de todos los números introducidos.")
    opcion = input("Dime una de las opciones (A, B, C, D):").upper()
    while opcion != "A" and opcion != "B" and opcion != "C" and opcion != "D":
        opcion = input("Dime una opción válida (A, B, C, D):").upper()
    return opcion


def calculaMedia(lista):
    suma = 0
    for i in range (len(lista)):
        suma = suma + lista[i]
    media = suma / len(lista)
    return media

def calculaPares(lista):
    listaPares = []
    for i in range (len(lista)):
        if lista[i] % 2 == 0:
            listaPares.append(lista[i])
    numeroDePares = len(listaPares)
    return numeroDePares

def calculaNegativos(lista):
    listaNegativos = []
    for i in range (len(lista)):
        if lista[i] < 0:
            listaNegativos.append(lista[i])
    numeroDeNegativos = len(listaNegativos)
    return numeroDeNegativos

def calculaSuma(lista):
    suma = 0
    for i in range (len(lista)):
        suma = suma + lista[i]
    return suma

lista = cargaLista()

opcion = printLeeOpcMenu()

match opcion:
    case "A":
        media = calculaMedia(lista)
        print(media)
    case "B":
        numPares = calculaPares(lista)
        print(numPares)
    case "C":
        numNegativos = calculaNegativos(lista)
        print(numNegativos)
    case "D":
        total = calculaSuma(lista)
        print(total)

print("Saliendo")