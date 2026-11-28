numero = int(input("Ingrese un número: "))
calculo = 0
puedoCalcular = True
while puedoCalcular:
    if numero <= 7:
        for i in range (numero, 8, 1):
            calculo = calculo + i
            print (i)
        print(calculo)
        puedoCalcular = False
    else:
        numero = int(input("Ingrese un número: "))