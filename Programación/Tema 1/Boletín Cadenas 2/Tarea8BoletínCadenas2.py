cadena = input("Escribe una cadena:")
caracter1 = input("Escribe un caracter de la cadena:")
caracter2 = input("Escribe otro caracter para sustituir ese:")
puedoBuscar = True
while puedoBuscar:
    if len(caracter1) == 1 and len(caracter2) == 1:
        for i in range(len(cadena)):
            if caracter1 == cadena[i]:
                #preguntar en clase que hacer 
        print("La cadena resultante es:", cadena)
        puedoBuscar = False
    else:
        print("Debes escribir los caracteres de solo un caracter")
        cadena = input("Escribe una cadena:")
        caracter1 = input("Escribe un caracter de la cadena:")
        caracter2 = input("Escribe otro caracter para sustituir ese:")
print("Fin")