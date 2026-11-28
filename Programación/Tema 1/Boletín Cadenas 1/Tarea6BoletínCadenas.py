#cadena = "12345"
#n = int(input("Dame un número:"))
#for i in range (len(cadena)-1, len(cadena)-n, -1):
#    cadena = cadena.pop(i)
#print(cadena)

cadena = "12345"
n = int(input("Dame un número:"))
resultado = ""
for i in range (0, len(cadena)-n, 1):
    resultado = resultado + cadena[i]
print(resultado)