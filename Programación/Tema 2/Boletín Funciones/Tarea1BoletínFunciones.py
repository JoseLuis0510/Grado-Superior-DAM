def obtieneYValidaDatosDeEntrada():
    num = int(input("Dame un nº:"))
    while num < 0:
        num = int(input("Dame un nº positivo"))
    return num

numero = obtieneYValidaDatosDeEntrada()
print(numero)