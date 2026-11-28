alumno = input("Dime nombre del alumno:")

while alumno !="exit":
    nota = int(input("Dime su nota:"))
    while nota >= 0 and nota <= 100:
        if nota >= 0 and nota <= 49:
            print("Suspenso")
        if nota >= 50 and nota <= 59:
            print("Suficiente")
        if nota >= 60 and nota <= 69:
            print("Bien")
        if nota >= 70 and nota <= 89:
            print("Notable")
        if nota >= 90 and nota <= 100:
            print("Sobresaliente")
        alumno = input("Dime nombre del alumno:")
        nota = int(input("Dime su nota:")) 