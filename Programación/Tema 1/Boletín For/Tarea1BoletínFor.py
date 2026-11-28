numero = int(input("Dame un número"))
if numero >= 0:
    for numVeces in range (1,numero+1):
        print(numVeces)
else:
    print("No es mayor")