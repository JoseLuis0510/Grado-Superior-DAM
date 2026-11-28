print("MENU:")
print("Introduzca 1 si quiere ver caracter a caracter de una cadena")
print("Introduzca 2 si desea ver el % de veces que aparece un caracter en una frase")
print("Introduzca exit para salir")
opcion = input("Dime una opción:")
cadena = ""
while opcion != "exit":
    if opcion == "1":
        print("Has elegido la opción 1")
        cadena = input("Escribe una cadena:")
        for i in cadena:
            print(i)
        opcion = input("Dime una opción:")    

    elif opcion == "2":
        print("Has elegido la opción 2")
        frase = input("Escribe una frase:")
        caracter = input("Escribe un caracter:")
        numeroDeVeces = 0
        i = 0
        if caracter in frase:
            for i in range (len(frase)):
                if frase[i] == caracter:
                    numeroDeVeces += 1
                i = i + 1
            porcentaje = (numeroDeVeces / len(frase)) * 100
            print("El caracter aparece un", porcentaje, "% de veces en la frase")
        else:
            print("El caracter no aparece en la frase")
        opcion = input("Dime una opción:")

    else:
        print("Opción Incorrecta")
        print("Introduzca 1 si quiere ver caracter a caracter de una cadena")
        print("Introduzca 2 si desea ver el % de veces que aparece un caracter en una frase")
        print("Introduzca exit para salir")
        opcion = input("Dime una opción:")

print("Fin")