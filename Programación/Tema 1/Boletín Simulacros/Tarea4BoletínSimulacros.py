año = int(input("Dime año:"))
while año > 0:
    if año % 4 == 0 and año % 100 != 0 and año % 400 == 0:
        print("El año", año, "es bisiesto")
    else:
        print("El año", año, "no es bisiesto")
    año = int(input("Dime año:"))