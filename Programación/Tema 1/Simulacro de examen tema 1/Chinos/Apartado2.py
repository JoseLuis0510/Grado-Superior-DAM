# Apartado 2
jugador = 0
maquina = 1
while jugador != maquina:
    jugador = int(input("Cuántas piedras quiere mostrar? (0-5):"))
    while jugador <= 0 and jugador >=5:
        jugador = int(input("Vuélva a introducir el número (0-5):"))

    apuesta = input("Cuál es su apuesta, par o impar? (P-I)")
    if apuesta != "P":
        apuesta = "I"

    import random
    maquina = random.randint(0, 5)

    print("Maquina escoge:", maquina)

    calculo = jugador + maquina
    print (calculo)
    if calculo % 2 == 0 and apuesta == "P":
        print("Jugador gana")
    elif calculo % 2 != 0 and apuesta == "I":
        print("Jugador gana")
    else:
        print("Máquina gana")
print("Fin")