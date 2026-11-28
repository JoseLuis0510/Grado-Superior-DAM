numero = int(input("Dame un nº"))
filaFinalyPrimera = "*" + (numero-2)*"#" + "*"
filaIntermedia = (("*@")*(numero-3))+"*"
for numFilas in range(1, numero+1):
    if numFilas == 1 or numFilas == numero:
        print(filaFinalyPrimera)
    else:
        print(filaIntermedia)