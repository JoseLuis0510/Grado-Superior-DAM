texto = "La inyección de SQL es un tipo de ciberataque encubierto en el cual un hacker inserta código propio en un sitio web con el fin de quebrantar las medidas de seguridad y acceder a datos protegidos. Una vez dentro, puede controlar la base de datos del sitio web y secuestrar la información de los usuarios. Le explicamos cómo funcionan los ataques de inyección de SQL, cómo combatirlos y cómo una herramienta antivirus potente lo puede proteger contra las consecuencias."
print("MENU:")
print("Pulsa A si deseas ver las frases separadas")
print("Pulsa B si deseas saber cuántas frases hay")
print("Pulsa C si deseas saber cuántas palabras hay")
print("Pulsa D si deseas saber cuántas palabras tiene cada frase")
print("Introduzca 9999 para salir")
opcion = input("Dime una opción:").upper()
while opcion != "9999":
    if opcion == "A":
        print("Has elegido la opción A")
        listaA = texto.split(".")
        for i in range(len(listaA)-1):
            print(listaA[i]+".")
        opcion = input("Dime una opción:").upper()
    elif opcion == "B":
        print("Has elegido la opción B")
        listaB = texto.split(".")
        print("El número de frases es:", len(listaB))
        opcion = input("Dime una opción:").upper()
    elif opcion == "C":
        print("Has elegido la opción C")
        listaC = texto.split()
        print("El número de palabras es:", len(listaC))
        opcion = input("Dime una opción:").upper()
    elif opcion == "D":
        print("Has elegido la opción D")
        listaD1 = texto.split(".")
        for i in range(len(listaD1)-1):
            listaD2 = listaD1[i].split()
            print("El numero de palabras de la frase", i+1, "es", len(listaD2))
        opcion = input("Dime una opción:").upper()
    else:
        print("Opción Incorrecta")
        opcion = input("Dime una opción:").upper()
print("Fin")