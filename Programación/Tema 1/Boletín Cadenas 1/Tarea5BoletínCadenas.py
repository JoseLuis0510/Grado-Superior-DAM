cadena = "87634"
numero = input("Dame un número:")
posicion = 0
noEncontrado = True
while posicion < len(cadena):
    if numero == cadena[posicion]:
        print ("El número", numero, "se encuentra en la posición", posicion)
        noEncontrado = False
    posicion += 1    
if noEncontrado:
    print ("-1")