# Apartado 3
jugador = 0
maquina = 1
ganaJugador = 0
ganaMaquina = 0
numPar = 0
numImpar = 0

while jugador != maquina:
    jugador = int(input("Cuántas piedras quiere mostrar? (0-5):"))
    while jugador <= 0 and jugador >=5:
        jugador = int(input("Vuélva a introducir el número (0-5):"))

    apuesta = input("Cuál es su apuesta, par o impar? (P-I)")
    if apuesta != "P":
        apuesta = "I"

    if apuesta == "P":
        numPar = numPar + 1
    elif apuesta == "I":
        numImpar = numImpar + 1

    import random
    maquina = random.randint(0, 5)

    print("Maquina escoge:", maquina)

    calculo = jugador + maquina
    print (calculo)
    if calculo % 2 == 0 and apuesta == "P":
        print("Jugador gana")
        ganaJugador = ganaJugador + 1
    elif calculo % 2 != 0 and apuesta == "I":
        print("Jugador gana")
        ganaJugador = ganaJugador + 1
    else:
        print("Máquina gana")
        ganaMaquina = ganaMaquina + 1

total= ganaMaquina + ganaJugador
print("El jugador gano:", ganaJugador, "veces")
print("La maquina gano:", ganaMaquina, "veces")
print("Hubo en total", total, "partidas")
if numPar > numImpar:
    print("La apuesta humana más frecuente fue la par" )
elif numPar < numImpar:
    print("La apuesta humana más frecuente fue la impar" )
print("Fin")