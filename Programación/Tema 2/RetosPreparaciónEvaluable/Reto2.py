def printLeeOpcMenu():
    opcion = ""
    filaMultiplicada = []
    while opcion != "Z":
        print("A. Crear tabla n x n")
        print("B. Mostrar tabla")
        print("C. Mostrar tabla por columnas")
        print("Z. Para salir")
        opcion = input("Dime una de las opciones (A, B, Z):").upper()
        while opcion != "A" and opcion != "B" and opcion != "Z":
            opcion = input("Dime una opción válida (A, B, Z):").upper()
            
        match opcion:
            case "A":
                n = int(input("Dime el numero para hacer n x n:"))
                filaPrimera = crearFilaPrimera(n)
                filaMultiplicada = calculaFilaMultaplicada(n, filaPrimera)
                print(filaPrimera)
                print(filaMultiplicada)
            case "B":
                mostrarMatrizMultiplicada(filaMultiplicada)


def crearFilaPrimera(numFila):
    matrizFilaPrimera = []
    for i in range (1, numFila+1):
        matrizFilaPrimera.append(i)
    return matrizFilaPrimera

def calculaFilaMultaplicada(numFila, filaPrimera):
    matrizMultiplicada = []
    filaMultiplicada = []
    for i in range (1, numFila+1):
        for j in range (len(filaPrimera)):
            numMultiplicado = filaPrimera[j] * i
            filaMultiplicada.append(numMultiplicado)
        matrizMultiplicada.append(filaMultiplicada)
        filaMultiplicada = []
    return matrizMultiplicada

def mostrarMatrizMultiplicada(filaMultiplicada):
    for i in range (len(filaMultiplicada)):
        fila = filaMultiplicada[i]
        print(fila)

printLeeOpcMenu()
print("Saliendo")