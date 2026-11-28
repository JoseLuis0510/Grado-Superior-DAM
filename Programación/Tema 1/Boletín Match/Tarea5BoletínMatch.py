numeroMes = int(input("Dime el número del mes"))
dia = int(input("Dime el dia del mes"))
match numeroMes:
    case 1 | 2 :
        print("Invierno")
    case 3:
        if dia <= 20:
            print("Invierno")
        elif dia > 20 and dia < 31:
            print("Primavera")
        else:
            print("Ese dia no existe")
    case 4 | 5 :
        print("Primavera")
    case 6:
        if dia <= 20:
            print("Primavera")
        elif dia > 20 and dia < 30:
            print("Verano")
        else:
            print("Ese dia no existe")
    case 7 | 8 :
        print("Verano")
    case 9:
        if dia <= 20:
            print("Verano")
        elif dia > 20 and dia < 30:
            print("Otoño")
        else:
            print("Ese dia no existe")
    case 10 | 11 :
        print("Otoño")
    case 12:
        if dia <= 20:
            print("Otoño")
        elif dia > 20 and dia < 31:
            print("Invierno")
        else:
            print("Ese dia no existe")