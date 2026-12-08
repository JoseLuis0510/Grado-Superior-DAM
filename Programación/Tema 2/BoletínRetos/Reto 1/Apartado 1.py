#Nombre del equipo (str)
#Partidos ganados (int)
#Partidos empatados (int)
#Partidos perdidos (int)
#Goles a favor (int)
#Goles en contra (int)

equipos = [
    ["Guzmanes FS", 7, 2, 1, 41, 22],
    ["Algaba Team", 6, 1, 3, 35, 28],
    ["Los Pinos", 5, 3, 2, 30, 25],
    ["Real Ribera", 4, 2, 4, 27, 27],
    ["Atlético Vega", 3, 1, 6, 22, 34],
    ["CD Torre", 1, 3, 6, 18, 37]
]

def getEquipo(equipos, nombre):
    listaEquipo = []
    i = 0
    encontrado = False
    while not encontrado and i < len(equipos):
        if equipos[i][0] == nombre:
            encontrado = True
        else:
            i = i +1
    if encontrado:
        listaEquipo = equipos[i]
    return listaEquipo

def calcularPuntos(equipos, nombre):
    listaEquipo = getEquipo(equipos, nombre)
    puntos = 0
    if listaEquipo != []:
        puntos = listaEquipo[1] * 3 + listaEquipo[2] * 1 + listaEquipo[3] * 0
    elif listaEquipo == []:
        puntos = -1
    return puntos

assert getEquipo(equipos, "CD Torre") == ["CD Torre", 1, 3, 6, 18, 37]
print(getEquipo(equipos, "CD Torre"))
assert getEquipo(equipos, "Betis") == []
print(getEquipo(equipos, "Betis"))
assert calcularPuntos(equipos, "Los Pinos") == 18
print(calcularPuntos(equipos, "Los Pinos"))
assert calcularPuntos(equipos, "Guzmanes FS") == 23
print(calcularPuntos(equipos, "Guzmanes FS"))
assert calcularPuntos(equipos, "Betis") == -1
print(calcularPuntos(equipos, "Betis"))
