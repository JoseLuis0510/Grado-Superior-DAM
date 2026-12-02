#Apartado 2

def mostrar_menu (listaSindicatosMenu, listaVotosMenu):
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
            registro = registrar_votos(listaSindicatosMenu, listaVotosMenu)
            listaSindicatos = registro[0]
            listaVotos = registro[1]
        case 2:
            print("Calculando el más votado")
        case 3:
            print("Presentando resultados agrupados")

    return opcion

def registrar_votos (listaSindicatos, listaVotos):
    nombreSindicato = input("Dime el nombre del sindicato:")
    nºVotos = int(input("Dime su número de votos:"))
    while nºVotos < 0:
        nºVotos = int(input("Dime su número de votos válido (Mayor o igual a 0):"))
    listaSindicatos.append(nombreSindicato)
    listaVotos.append(nºVotos)
    return [listaSindicatos, listaVotos]

opcion = 0 #aqui me da igual el valor inicial, con que sea un positivo o el cero sirve
listaSindicatos = []
listaVotos = []

while opcion >= 0:
    opcion = mostrar_menu(listaSindicatos, listaVotos)
print("Fin del programa")