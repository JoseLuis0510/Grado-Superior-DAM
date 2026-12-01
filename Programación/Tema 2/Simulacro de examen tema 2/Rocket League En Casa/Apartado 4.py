# Apartado 4

def printLeeOpcMenu():
    opcion = ""
    fase = ""
    datosEquipos = [0, 0, 0, 0, 0, 0]
    
    while opcion != "S":
        print("R) Registrar puntuaciones de equipo")
        print("L) Listar equipos y su puntuación por fase")
        print("C) Clasificados por fase")
        print("S) Salir")

        opcion = input("Dime una de las opciones (R, L, C, S):").upper()

        while opcion != "R" and opcion != "L" and opcion != "C" and opcion != "S":
            print("Opción incorrecta")
            print("R) Registrar puntuaciones de equipo")
            print("L) Listar equipos y su puntuación por fase")
            print("C) Clasificados por fase")
            print("S) Salir")
            opcion = input("Elige una correcta (R, L, C, S):").upper()
            
        match opcion:
            case "R":
                fase = cuálEsLaFase()
                datosEquipos = registroPuntuaciones(fase, datosEquipos)
                print(datosEquipos)
                print("===========================================")
                print("Datos registrados correctamente")
                print("===========================================")
            case "L":
                fase = cuálEsLaFase()
                listarPuntuacionesEquipo(fase, datosEquipos)
            case "C":
                fase = cuálEsLaFase()
                calculaClasificados(fase, datosEquipos)

def cuálEsLaFase():
    fase = input("Dime la fase (inicial, semifinal o final):").lower()
    while fase != "inicial" and fase != "semifinal" and fase != "final":
        fase = input("Dime una fase correcta (inicial, semifinal o final):").lower()
    return fase

def registroPuntuaciones(fase, datosEquipo):
    match fase:
        case "inicial":
            n = 8
            listaEquiposInicial = []
            listaPuntosInicial = []
            for i in range (n):
                equipos = input("Dime el nombre del equipo:")
                puntos = int(input("Dime sus puntos:"))
                listaEquiposInicial.append(equipos)
                listaPuntosInicial.append(puntos)
                equipos = ""
                puntos = 0
                datosEquipo[0]=listaEquiposInicial
                datosEquipo[1]=listaPuntosInicial

        case "semifinal":
            n = 4
            listaEquiposSemi = []
            listaPuntosSemi = []
            for i in range (n):
                equipos = input("Dime el nombre del equipo:")
                puntos = int(input("Dime sus puntos:"))
                listaEquiposSemi.append(equipos)
                listaPuntosSemi.append(puntos)
                equipos = ""
                puntos = 0
                datosEquipo[2]=listaEquiposSemi
                datosEquipo[3]=listaPuntosSemi

        case "final":
            n = 2
            listaEquiposFinal = []
            listaPuntosFinal = []
            for i in range (n):
                equipos = input("Dime el nombre del equipo:")
                puntos = int(input("Dime sus puntos:"))
                listaEquiposFinal.append(equipos)
                listaPuntosFinal.append(puntos)
                equipos = ""
                puntos = 0
                datosEquipo[4]=listaEquiposFinal
                datosEquipo[5]=listaPuntosFinal
    return datosEquipo

def listarPuntuacionesEquipo(fase, datosEquipos):
    print("===================================")
    print("Fase", fase)
    print("===================================")

    if fase == "inicial":
        if datosEquipos[0] == 0 or datosEquipos[1] == 0:
            print("===================================")
            print("La Fase XXXXXXX no ha sido registrada en el sistema")
            print("===================================")
        else:
            for i in range (len(datosEquipos[0])):
                print("El equipo", datosEquipos[0][i], "ha obtenido", datosEquipos[1][i], "puntos")

    elif fase == "semifinal":
        if datosEquipos[2] == 0 or datosEquipos[3] == 0:
            print("===================================")
            print("La Fase XXXXXXX no ha sido registrada en el sistema")
            print("===================================")

        else:
            for i in range (len(datosEquipos[2])):
                print("El equipo", datosEquipos[2][i], "ha obtenido", datosEquipos[3][i], "puntos")

    elif fase == "final":
        if datosEquipos[4] == 0 or datosEquipos[5] == 0:
            print("===================================")
            print("La Fase XXXXXXX no ha sido registrada en el sistema")
            print("===================================")
        else:
            for i in range (len(datosEquipos[4])):
                print("El equipo", datosEquipos[4][i], "ha obtenido", datosEquipos[5][i], "puntos")

def calculaClasificados (fase, datosEquipos):
    if fase == "inicial":
        if datosEquipos[0] == 0 or datosEquipos[1] == 0:
            print("===================================")
            print("La Fase XXXXXXX no ha sido registrada en el sistema")
            print("===================================")
        else:    
            print("===================================")
            print("Clasificados en Fase", fase)
            print("===================================")
            listaClasificados = [[0, 0, 0, 0], [0, 0, 0, 0]] #lista de equipos y lista de puntos
            listaDeEquipos = datosEquipos[0]
            listaDePuntos = datosEquipos[1]
            puntoMax = 0
            equipoMax = ""
            j = 0
            for i in range (4): #4 clasificados
                puntoMax = listaDePuntos[0]
                equipoMax = listaDeEquipos[0]
                while j < len(listaDePuntos): #datosEquipos[0] es la lista de equipos iniciales y datosEquipos[1] es la lista de puntos iniciales len iguales
                    if puntoMax < listaDePuntos[j]:
                        puntoMax = listaDePuntos[j]
                        equipoMax = listaDeEquipos[j]
                    j += 1
                listaClasificados[0][i] = equipoMax
                listaClasificados[1][i] = puntoMax
                print("El equipo", listaClasificados[0][i], "con", listaClasificados[1][i], "puntos")
                listaDePuntos.remove(puntoMax)
                listaDeEquipos.remove(equipoMax)
                j = 0

    elif fase == "semifinal":
        if datosEquipos[2] == 0 or datosEquipos[3] == 0:
            print("===================================")
            print("La Fase XXXXXXX no ha sido registrada en el sistema")
            print("===================================")

        else:
            print("===================================")
            print("Clasificados en Fase", fase)
            print("===================================")
            listaClasificados = [[0, 0], [0, 0]] #lista de equipos y lista de puntos
            listaDeEquipos = datosEquipos[2]
            listaDePuntos = datosEquipos[3]
            puntoMax = 0
            equipoMax = ""
            j = 0
            for i in range (2): #2 clasificados
                puntoMax = listaDePuntos[0]
                equipoMax = listaDeEquipos[0]
                while j < len(listaDePuntos): #datosEquipos[2] es la lista de equipos semifinales y datosEquipos[3] es la lista de puntos semifinales len iguales
                    if puntoMax < listaDePuntos[j]:
                        puntoMax = listaDePuntos[j]
                        equipoMax = listaDeEquipos[j]
                    j += 1
                listaClasificados[0][i] = equipoMax
                listaClasificados[1][i] = puntoMax
                print("El equipo", listaClasificados[0][i], "con", listaClasificados[1][i], "puntos")
                listaDePuntos.remove(puntoMax)
                listaDeEquipos.remove(equipoMax)
                j = 0


    elif fase == "final":
        if datosEquipos[4] == 0 or datosEquipos[5] == 0:
            print("===================================")
            print("La Fase XXXXXXX no ha sido registrada en el sistema")
            print("===================================")
        else:
            print("===================================")
            print("Ganador en Fase", fase)
            print("===================================")
            listaClasificados = [[0], [0]] #lista de equipos y lista de puntos
            listaDeEquipos = datosEquipos[4]
            listaDePuntos = datosEquipos[5]
            puntoMax = 0
            equipoMax = ""
            j = 0
            puntoMax = listaDePuntos[0]
            equipoMax = listaDeEquipos[0]
            while j < len(listaDePuntos): #datosEquipos[4] es la lista de equipos finales y datosEquipos[5] es la lista de puntos finales len iguales
                if puntoMax < listaDePuntos[j]:
                    puntoMax = listaDePuntos[j]
                    equipoMax = listaDeEquipos[j]
                j += 1
            listaClasificados[0][0] = equipoMax
            listaClasificados[1][0] = puntoMax
            print("El equipo", listaClasificados[0][0], "con", listaClasificados[1][0], "puntos")
            listaDePuntos.remove(puntoMax)
            listaDeEquipos.remove(equipoMax)

printLeeOpcMenu()
print("Saliendo")