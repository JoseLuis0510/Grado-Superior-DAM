numeroFin = int(input("Dame un número"))
if numeroFin >= 0:
    suma = 0
    for numero in range (1,numeroFin+1):
        suma = suma + numero
    print("La suma de los números del 1 al que has dicho es:", suma)
else:
    print("El número no es mayor a 0")