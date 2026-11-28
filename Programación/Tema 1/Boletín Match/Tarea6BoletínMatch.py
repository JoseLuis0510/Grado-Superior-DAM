habitación1 = "1.Azul, tiene 2 camas y está en la primera planta"
habitación2 = "2.Roja, tiene 1 cama y está en la primera planta"
habitación3 = "3.Verde tiene 3 camas y está en la segunda planta"
habitación4 = "4.Rosa tiene 2 camas y está en la segunda planta"
habitación5 = "5.Gris tiene 1 cama y está en la  tercera planta"
opciones = int(input("Qué opción quieres? 1/2"))
match opciones:
    case 1:
        print("Habitaciones")
        print(habitación1)
        print(habitación2)
        print(habitación3)
        print(habitación4)
        print(habitación5)
    case 2 :
        númeroHabitación = int(input("Cuál habitación quieres? 1-5"))
        match númeroHabitación:
            case 1:
                print(habitación1)
            case 2:
                print(habitación2)
            case 3:
                print(habitación3)
            case 4:
                print(habitación4)
            case 5:
                print(habitación5)
            case _:
                print("Número erroneo")
    case _:
        print("Número erroneo")