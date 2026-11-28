numero = int(input("Dame un nº"))
filaFinalyPrimera = numero*"*"
filaIntermedia = "*" + (numero-2)*" " + "*"
for numFilas in range(1, numero+1):
    if numFilas == 1 or numFilas == numero:
        print(filaFinalyPrimera)
    else:
        print(filaIntermedia)