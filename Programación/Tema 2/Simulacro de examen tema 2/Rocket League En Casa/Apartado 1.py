#Apartado 1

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
            
printLeeOpcMenu()
print("Saliendo")