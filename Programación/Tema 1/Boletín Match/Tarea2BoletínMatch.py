dia = input("Qué día es?")  
match dia:
    case "Lunes":
        print("8-9 FOL" \
        "9-10 EDE" \
        "10-11 PROG" \
        "11-11:30 Recreo" \
        "11:30-12 PROG" \
        "12-14 BBDD")
    case "Sabado":
        print("Día de estudio y reflexión")
    case "Domingo":
        print("Día de estudio y reflexión")
    case _:
        print("El valor es incorrecto")