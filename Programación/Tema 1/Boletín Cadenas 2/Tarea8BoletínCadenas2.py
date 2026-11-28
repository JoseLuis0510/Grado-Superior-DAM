cadena = input("Escribe una cadena:")
caracter1 = input("Escribe un caracter de la cadena:")
caracter2 = input("Escribe otro caracter para sustituir ese:")

if caracter1 in cadena:
    while len(caracter1) != 1 or len(caracter2) != 1:
        print("Debes escribir los caracteres de tamaño 1")
        caracter1 = input("Escribe un caracter de la cadena:")
        caracter2 = input("Escribe otro caracter para sustituir ese:")
    cadena = cadena.replace(caracter1, caracter2)
    print("La cadena resultante es:", cadena)

else:
    print("El caracter no se encuentra en la cadena")
    print("Fin")

#otra forma

cadena = input("Escribe una cadena:")
caracter1 = input("Escribe un caracter de la cadena:")
caracter2 = input("Escribe otro caracter para sustituir ese:")

if caracter1 in cadena:
    while len(caracter1) != 1 or len(caracter2) != 1:
        print("Debes escribir los caracteres de tamaño 1")
        caracter1 = input("Escribe un caracter de la cadena:")
        caracter2 = input("Escribe otro caracter para sustituir ese:")
    for i in range (len(cadena)):
        if cadena[i] == caracter1:
            cadena = cadena[0:i] + caracter2 + cadena[i+1:len(cadena)]
    print("La cadena resultante es:", cadena)

else:
    print("El caracter no se encuentra en la cadena")
    print("Fin")