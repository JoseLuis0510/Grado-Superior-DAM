# Apartado 2
print("===== BRAWL STARTS REGISTRO =====")
print("1. Guardar datos del brawler")
print("2. Registrar partida")
print("3. Mostrar resumen")
print("4. Terminar programa")
print("Selecciona una opción")

opcion = input("Digame una opción (1, 2, 3, 4):")

while opcion != "4":
    while opcion != "1" and opcion != "2" and opcion != "3" and opcion != "4":    
        print("Opción no válida")
        opcion = input("Digame una opcion válida (1, 2, 3, 4):")
    if opcion == "1":
        print("Guardando los datos de un brawler")
        brawler = (input("Dime el nombre del brawler:"))
        rareza = (input("Dime la rareza común, rara, épico o legendario (C, R, E L):")).upper()
        while  rareza != "C" and rareza != "R" and rareza != "E" and rareza != "L":
            rareza = (input("La rareza debe ser común, rara, épico o legendario (C, R, E L):")).upper()
        trofeosIniciales = int(input("Dime el nº de trofeos iniciales:"))
        numeroPartidas = 0 
        print("Registrados los datos del brawler:", brawler)
    elif opcion == "2":
        print("Registrando")
    elif opcion == "3":
        print("Resumiendo")
        
    print("===== BRAWL STARTS REGISTRO =====")
    print("1. Guardar datos del brawler")
    print("2. Registrar partida")
    print("3. Mostrar resumen")
    print("4. Terminar programa")
    print("Selecciona una opción")
    opcion = input("Digame una opción (1, 2, 3, 4):")

print("Fin")