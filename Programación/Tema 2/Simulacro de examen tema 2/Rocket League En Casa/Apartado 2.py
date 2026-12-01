#Apartado 2

def printLeeOpcMenu():
    opcion = ""
    fase = ""
    datosEquipos = [[0,0],[0,0],[0,0]]
    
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
                datosEquipo[0][0]=listaEquiposInicial
                datosEquipo[0][1]=listaPuntosInicial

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
                datosEquipo[1][0]=listaEquiposSemi
                datosEquipo[1][1]=listaPuntosSemi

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
                datosEquipo[2][0]=listaEquiposFinal
                datosEquipo[2][1]=listaPuntosFinal

    return datosEquipo

#listaEquiposInicial, listaPuntosInicial... = registroPuntuaciones(fase)[0], [1]...

printLeeOpcMenu()
print("Saliendo")