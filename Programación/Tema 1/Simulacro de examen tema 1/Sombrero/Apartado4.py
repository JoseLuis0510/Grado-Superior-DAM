# Apartado 4
print("===============================")
print(" SOMBRERO SELECCIONADOR")
print("===============================")
print("1. Seleccionar casa para un alumno")
print("2. Mostrar estadísticas")
print("Elige una opción. Si quieres salir del programa, escribe la opción 1 y el nombre del personaje innombrable")

opcion = input("Digame una opción:")
alumno = ""
totalAlumnos = 0
numGry = 0
numSly = 0
numHuf = 0
numRav = 0

while opcion != 1 and alumno != "Voldemort":
    while opcion != "1" and opcion != "2":    
        opcion = input("Digame una opcion válida:")

    if opcion == "1":
        print("Ejecutando y seleccionando casa")
        alumno = input("Digame el nombre del alumno:")
        casa = ""
        import random
        numero = random.randint(1, 4)
        match numero:
            case 1:
                casa = "Gryffindor"
                numGry = numGry + 1
            case 2:
                casa = "Slytherin"
                numSly = numSly + 1
            case 3:
                casa = "Hufflepuff"
                numHuf = numHuf + 1
            case 4:
                casa = "Ravenclaw" 
                numRav = numRav + 1
        if alumno != "Voldemort":
            print("El Sombrero dice que", alumno, "pertenece a", casa)
        totalAlumnos = totalAlumnos + 1

    elif opcion == "2":
        print("Ejecutando y mostrar estadísticas")
        print("Total de alumnos:", totalAlumnos)
        print("Gryffindor:", numGry)
        print("Slytherin:", numSly)
        print("Hufflepuff:", numHuf)
        print("Ravenclaw:", numRav)

    if alumno != "Voldemort":
        print("===============================")
        print(" SOMBRERO SELECCIONADOR")
        print("===============================")
        print("1. Seleccionar casa para un alumno")
        print("2. Mostrar estadísticas")
        print("Elige una opción. Si quieres salir del programa, escribe la opción 1 y el nombre del personaje innombrable")

        opcion = input("Digame una opción:")
    
print("Apparition, transpórtame a otro sitio")