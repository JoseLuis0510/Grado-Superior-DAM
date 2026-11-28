numero = int(input("Dime un número"))
match numero :
    case 0:
        print("Cero")
    case 1:
        print("Uno")
    case 2:
        print("Dos")
    case _:
        print("Otros")
