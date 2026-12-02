# Apartado 4
print("===== BRAWL STARTS REGISTRO =====")
print("1. Guardar datos del brawler")
print("2. Registrar partida")
print("3. Mostrar resumen")
print("4. Terminar programa")
print("Selecciona una opción")

opcion = input("Digame una opción (1, 2, 3, 4):")
escogido1Primero = True

while opcion != "4":
    while opcion != "1" and opcion != "2" and opcion != "3" and opcion != "4":    
        print("Opción no válida")
        opcion = input("Digame una opcion válida (1, 2, 3, 4):")

    if opcion == "1":
        print("Guardando los datos de un brawler")
        brawler = (input("Dime el nombre del brawler:"))
        rareza = (input("Dime la rareza común, rara, épico o legendario (C, R, E L):")).upper()
        while  rareza != "C" and rareza != "R" and rareza != "E" and rareza != "L":
            rareza = (input("La rareza debe ser común, rara, épico o legendario (C, R, E L):")).upper()
        trofeosIniciales = int(input("Dime el nº de trofeos iniciales:"))
        trofeosTotales = trofeosIniciales
        numeroPartidas = 0
        print("Registrados los datos del brawler:", brawler)
        escogido1Primero = False

    elif opcion == "2":
        print("Registrando")
        trofeosAdquiridos = 0
        modoDeJuego = (input("Dime el modo de juego atrapagemas, balón brawl, noqueo o supervivencia (G, B, N, S):")).upper()
        while  modoDeJuego != "G" and modoDeJuego != "B" and modoDeJuego != "N" and modoDeJuego != "S":
            modoDeJuego = (input("El modo de juego tiene que ser atrapagemas, balón brawl, noqueo o supervivencia (G, B, N, S):")).upper()

        if modoDeJuego == "G" or modoDeJuego == "B" or modoDeJuego == "N":
            resultado = (input("Dime el resultado victoria, derrota o empate (V, D, E):"))
            if resultado == "V":
                trofeosAdquiridos = trofeosAdquiridos + 10
            elif resultado == "D":
                trofeosAdquiridos = trofeosAdquiridos - 5
            elif resultado == "E":
                trofeosAdquiridos = trofeosAdquiridos

        elif modoDeJuego == "S":
            posicion = int(input("Dime la posicion (un nº entero):"))
            trofeosAdquiridos = trofeosAdquiridos + (12 - (2 * posicion)) #pongo el () por si acaso
            
        trofeosTotales = trofeosTotales + trofeosAdquiridos
        print("El brawler", brawler, "ha conseguido:", trofeosAdquiridos, "trofeos en esta partida, quedando su total de trofeos a", trofeosTotales)
        numeroPartidas = numeroPartidas + 1
        print("El brawler ha hecho en total:", numeroPartidas, "partidas")

    elif opcion == "3":
        while escogido1Primero:
            opcion = input("Debes guardar tu brawler en la opcion 1 primero:")
        print("Resumiendo")
        print("Nombre del brawler:", brawler)
        print("Rareza:", rareza)
        print("Nº de partidas:", numeroPartidas)
        print("Nº de trofeos alcanzados", trofeosTotales)
        
    print("===== BRAWL STARTS REGISTRO =====")
    print("1. Guardar datos del brawler")
    print("2. Registrar partida")
    print("3. Mostrar resumen")
    print("4. Terminar programa")
    print("Selecciona una opción")
    opcion = input("Digame una opción (1, 2, 3, 4):")

print("Fin")