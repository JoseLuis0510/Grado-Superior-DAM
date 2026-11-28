numero = input("Dame un nº:")
resultado = ""
for i in range (len(numero)-1, -1, -1):
    resultado = resultado + numero[i]
print(resultado)