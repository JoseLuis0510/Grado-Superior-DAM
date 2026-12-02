#Apartado 1

def mostrar_menu ():
    print("===ELECCIONES SINDICALES===")
    print("1. Registrar votos")
    print("2. Sindicato más votado")
    print("3. Resultados agrupados")
    print("Introduce un número negativo para salir")
    opcion = int(input("Dime una de las opciones (1, 2, 3 o nº negativo):"))

    while (opcion != 1 and opcion != 2 and opcion != 3 and opcion > 3) or opcion == 0:
        print("===ELECCIONES SINDICALES===")
        print("1. Registrar votos")
        print("2. Sindicato más votado")
        print("3. Resultados agrupados")
        print("Introduce un número negativo para salir")
        opcion = int(input("Elige una correcta (1, 2, 3 o nº negativo):"))

    match opcion:
        case 1:
            print("Registrando")
        case 2:
            print("Calculando el más votado")
        case 3:
            print("Presentando resultados agrupados")

    return opcion

opcion = 0 #aqui me da igual el valor inicial, con que sea un positivo o el cero sirve
while opcion >= 0:
    opcion = mostrar_menu()
print("Fin del programa")