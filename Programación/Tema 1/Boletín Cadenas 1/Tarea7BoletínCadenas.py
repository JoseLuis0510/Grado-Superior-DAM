cadena = "12345"
n = int(input("Dame un número:"))
resultado = ""
for i in range (n, len(cadena), 1):
    resultado = resultado + cadena[i]
print(resultado)