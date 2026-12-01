# Apartado 1
print("===============================")
print(" SOMBRERO SELECCIONADOR")
print("===============================")
print("1. Seleccionar casa para un alumno")
print("2. Mostrar estadísticas")
print("Elige una opción. Si quieres salir del programa, escribe la opción 1 y el nombre del personaje innombrable")

opcion = input("Digame una opción:")

while opcion != "1" and opcion != "2":    
    opcion = input("Digame una opcion válida:")

if opcion == "1":
    print("Ejecutando y seleccionando casa")
elif opcion == "2":
    print("Ejecutando y mostrar estadísticas")