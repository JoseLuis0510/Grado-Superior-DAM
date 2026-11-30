import random

def printLeeOpcMenu(lista):
    print("A. Conocer el mayo")
    print("B. Conocer el menor")
    print("C. Obtener la suma de todos los números")
    print("D. Obtener la media")
    print("E. Sustituir el valor de un elemento por otro número introducido por teclado")
    print("F. Mostrar todos los números")
    print("Pon Z para salir")
    opcion = input("Dime una de las opciones (A, B, C, D, E, F, Z):").upper()
    while opcion != "A" and opcion != "B" and opcion != "C" and opcion != "D" and opcion != "E" and opcion != "F" and opcion != "Z":
        opcion = input("Dime una opción válida (A, B, C, D, E, F, Z):").upper()

    match opcion:
        case "A":
            mayor = calculaMayor(lista)
            print(mayor)
        case "B":
            menor = calculaMenor(lista)
            print(menor)
        case "C":
            total = calculaSuma(lista)
            print(total)
        case "D":
            media = calculaMedia(lista)
            print(media)
        case "E":
            sustituido = sustituirValor(lista)
            print(sustituido)
        case "F":
            print(lista)
    return opcion

def cargaLista():
    lista = []
    numero = random.randint(0, 100)
    for i in range (100):
        lista.append(numero)
        numero = random.randint(0, 100)
    return lista

def calculaMayor(lista):
    for i in range(len(lista)-1):
        if lista[i] > lista[i+1]:
            numeroMayor = lista[i]
    return numeroMayor

def calculaMenor(lista):
    for i in range(len(lista)-1):
        if lista[i] < lista[i+1]:
            numeroMenor = lista[i]
    return numeroMenor

def calculaMedia(lista):
    suma = 0
    for i in range (len(lista)):
        suma = suma + lista[i]
    media = suma / len(lista)
    return media

def calculaSuma(lista):
    suma = 0
    for i in range (len(lista)):
        suma = suma + lista[i]
    return suma

def sustituirValor(lista):
    print(lista)
    posicion = int(input("Dime la posición del elemento que quieres cambiar:"))
    sustituto = int(input("Dime el nuevo valor:"))
    listaNueva = lista[0:posicion] + sustituto + lista[posicion+1, len(lista)]
    return listaNueva
    
lista = cargaLista()

opcion = ""
while opcion != "Z":
    opcion = printLeeOpcMenu(lista)
print("Saliendo")