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

def diferenciaGoles(equipos, nombre):
    listaEquipo = getEquipo(equipos, nombre)
    diferencia = 0
    if listaEquipo != []:
        diferencia = listaEquipo[4] - listaEquipo[5]
    elif listaEquipo == []:
        diferencia = 0
    return diferencia

def getEquiposDiferenciaPositiva(equipos):
    listaEquiposPositiva = []
    for i in range (len(equipos)):
        equipo = equipos[i][0] 
        diferencia = diferenciaGoles(equipos, equipo)
        if diferencia > 0:
            listaEquiposPositiva.append(equipo)
    return listaEquiposPositiva

def porcentajeVictorias(equipos, nombre):
    listaEquipo = getEquipo(equipos, nombre)
    totalJugados = listaEquipo[1] + listaEquipo[2] + listaEquipo[3]
    ganados = listaEquipo[1]
    porcentaje = 0
    if listaEquipo != []:
        porcentaje = (ganados / totalJugados) * 100
        porcentaje = round(porcentaje, 1)
    elif listaEquipo == []:
        porcentaje = 0.0
    return porcentaje

def getLider(equipos):
    lider = [0, 0]
    puntos = 0
    for i in range (len(equipos)):
        puntos = equipos[i][1] * 3 + equipos[i][2] * 1 + equipos[i][3] * 0
        if lider[1] < puntos:
            lider[0] = equipos[i][0]
            lider[1] = puntos
        elif lider[1] == puntos:
            diferenciaLider = diferenciaGoles(equipos, lider[0])
            diferenciaEquipo = diferenciaGoles(equipos, equipos[i][0])
            if diferenciaLider < diferenciaEquipo:
                lider[0] = equipos[i][0]
                lider[1] = puntos
    return lider

def registrarPartido(equipos, local, golesLocal, visitante, golesVisitante):
    listaEquipoLocal = getEquipo(equipos, local)
    listaEquipoVisitante = getEquipo(equipos, visitante)
    if listaEquipoLocal != [] and listaEquipoVisitante != []:
        if golesLocal > golesVisitante:
            listaEquipoLocal[1] += 1
            listaEquipoVisitante[3] += 1
        elif golesLocal < golesVisitante:
            listaEquipoLocal[3] += 1
            listaEquipoVisitante[1] += 1
        elif golesLocal == golesVisitante:
            listaEquipoLocal[2] += 1
            listaEquipoVisitante[2] += 1
        listaEquipoLocal[4] += golesLocal
        listaEquipoLocal[5] += golesVisitante
        listaEquipoVisitante[4] += golesVisitante
        listaEquipoVisitante[5] += golesLocal
    return [listaEquipoLocal, listaEquipoVisitante]

partido = registrarPartido(equipos, "CD Torre", 4, "Guzmanes FS", 2)
partido[0] = equipos[5]
partido[1] = equipos[0]

assert partido == [["CD Torre", 2, 3, 6, 22, 39], ["Guzmanes FS", 7, 2, 2, 43, 26]]
print(partido)
print(equipos)

assert getEquipo(equipos, "CD Torre") == ["CD Torre", 2, 3, 6, 22, 39]
print(getEquipo(equipos, "CD Torre"))

assert getEquipo(equipos, "Guzmanes FS") == ["Guzmanes FS", 7, 2, 2, 43, 26]
print(getEquipo(equipos, "Guzmanes FS"))