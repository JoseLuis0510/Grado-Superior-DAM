dia = input("Qué día es?") 
dia = dia.upper()
match dia:
    case "LUNES":
        print("8-9 FOL" \
        "9-10 EDE" \
        "10-11 PROG" \
        "11-11:30 Recreo" \
        "11:30-12 PROG" \
        "12-14 BBDD")
    case "SABADO":
        print("Día de estudio y reflexión")
    case "DOMINGO":
        print("Día de estudio y reflexión")
    case _:
        print("El valor es incorrecto")