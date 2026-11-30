#Apartado 3

def printLeeOpcMenu():
    opcion = ""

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
                datosEquipos = registroPuntuaciones(fase)
                print(datosEquipos)
                print("===========================================")
                print("Datos registrados correctamente")
                print("===========================================")

def cuálEsLaFase():
    fase = input("Dime la fase (inicial, semifinal o final):").lower()
    while fase != "inicial" and fase != "semifinal" and fase != "final":
        fase = input("Dime una fase correcta (inicial, semifinal o final):").lower()
    return fase

def registroPuntuaciones(fase):
    listaEquipos = []
    listaPuntos = []
    match fase:
        case "inicial":
            n = 8
        case "semifinal":
            n = 4
        case "final":
            n = 2

    for i in range (n):
        equipos = input("Dime el nombre del equipo:")
        puntos = int(input("Dime sus puntos:"))
        listaEquipos.append(equipos)
        listaPuntos.append(puntos)
        equipos = ""
        puntos = 0

    return [listaEquipos, listaPuntos]

def listarPuntuacionesEquipo(fase):
    print("===================================")
    print("Fase", fase)
    print("===================================")
    nombreYPuntosEquipos = datosEquipos
    nombreEquipos = 
    for i in range (len()):
        for j in range 
            nombreEquipo = [i]
            print("El equipo", ,"ha obtenido", , "puntos")

printLeeOpcMenu()
print("Saliendo")