numero = int(input("Dame un nº"))
if numero%2 != 0:
    filaFinalyPrimera = "*" + (numero-2)*"0" + "*"
    filaIntermedia1 = (("*@")*(numero-3))+"*"
    filaIntermedia2 = "*" + (numero-2)*"#" + "*"
    for numFilas in range(1, numero+1):
        if numFilas == 1 or numFilas == numero:
            print(filaFinalyPrimera)
        else:
            if numFilas == (numero//2)+1:
                print(filaIntermedia2)
            else:
                print(filaIntermedia1)
else:
    print("El nº introducido no es impar, por favor introduce un nº impar")