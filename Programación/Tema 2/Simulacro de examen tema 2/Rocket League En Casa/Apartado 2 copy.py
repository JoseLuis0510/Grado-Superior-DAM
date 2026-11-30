#Apartado 2

def printLeeOpcMenu():
    opcion = ""
    fase = ""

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
                listaInicial = [] #len(listaInicial) = 8, listaInicial = [[n1,n2,...n8], [p1, p2,...p8]]
                listaSemifinal = [] #len(listaSemifinal) = 4 [[n1, n2,...n4], [p1, p2,...p4]]
                listaFinal = [] #len(listaInicial) = 2 [[n1, n2], [p1, p2]]
                fase = cuálEsLaFase()
                datosEquipos = registroPuntuaciones(fase)
                listaInicial.append(datosEquipos[0])
                listaInicial.append(datosEquipos[1])
                listaSemifinal.append(datosEquipos[2])
                listaSemifinal.append(datosEquipos[3])
                listaFinal.append(datosEquipos[4])
                listaFinal.append(datosEquipos[5])
                print(listaInicial, listaSemifinal, listaFinal)
                print("===========================================")
                print("Datos registrados correctamente")
                print("===========================================")

def cuálEsLaFase():
    fase = input("Dime la fase (inicial, semifinal o final):").lower()
    while fase != "inicial" and fase != "semifinal" and fase != "final":
        fase = input("Dime una fase correcta (inicial, semifinal o final):").lower()
    return fase

def registroPuntuaciones(fase):
    listaEquiposInicial = []
    listaPuntosInicial = []
    listaEquiposSemi = []
    listaPuntosSemi = []
    listaEquiposFinal = []
    listaPuntosFinal = []

    match fase:
        case "inicial":
            n = 8
            for i in range (n):
                equipos = input("Dime el nombre del equipo:")
                puntos = int(input("Dime sus puntos:"))
                listaEquiposInicial.append(equipos)
                listaPuntosInicial.append(puntos)
                equipos = ""
                puntos = 0

        case "semifinal":
            n = 4
            for i in range (n):
                equipos = input("Dime el nombre del equipo:")
                puntos = int(input("Dime sus puntos:"))
                listaEquiposSemi.append(equipos)
                listaPuntosSemi.append(puntos)
                equipos = ""
                puntos = 0

        case "final":
            n = 2
            for i in range (n):
                equipos = input("Dime el nombre del equipo:")
                puntos = int(input("Dime sus puntos:"))
                listaEquiposFinal.append(equipos)
                listaPuntosFinal.append(puntos)
                equipos = ""
                puntos = 0

    return [listaEquiposInicial, listaPuntosInicial, 
            listaEquiposSemi, listaPuntosSemi,
            listaEquiposFinal, listaPuntosFinal]
#listaEquiposInicial, listaPuntosInicial... = registroPuntuaciones(fase)[0], [1]...

printLeeOpcMenu()
print("Saliendo")