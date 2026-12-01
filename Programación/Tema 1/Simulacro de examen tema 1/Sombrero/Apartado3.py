# Apartado 3
print("===============================")
print(" SOMBRERO SELECCIONADOR")
print("===============================")
print("1. Seleccionar casa para un alumno")
print("2. Mostrar estadísticas")
print("Elige una opción. Si quieres salir del programa, escribe la opción 1 y el nombre del personaje innombrable")

opcion = input("Digame una opción:")
alumno = ""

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
            case 2:
                casa = "Slytherin"
            case 3:
                casa = "Hufflepuff"
            case 4:
                casa = "Ravenclaw" 
        if alumno != "Voldemort":
            print("El Sombrero dice que", alumno, "pertenece a", casa)

    elif opcion == "2":
        print("Ejecutando y mostrar estadísticas")

    if alumno != "Voldemort":
        print("===============================")
        print(" SOMBRERO SELECCIONADOR")
        print("===============================")
        print("1. Seleccionar casa para un alumno")
        print("2. Mostrar estadísticas")
        print("Elige una opción. Si quieres salir del programa, escribe la opción 1 y el nombre del personaje innombrable")

        opcion = input("Digame una opción:")
    
print("Apparition, transpórtame a otro sitio")