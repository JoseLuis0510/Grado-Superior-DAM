numero = int(input("Introduce un numero:"))
resultado = 1
texto = ""
for i in range (numero, 1, -1 ):
    texto = "*"+str(i)+texto
    resultado = resultado * i    
#imprime 5!= 1*2*3*4*5 = 120
print(str(1) + texto)
print(numero, "! =", resultado)