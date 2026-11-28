numeroTabla = int(input("Qué número quieres multiplicar hasta el 10?"))
for numero in range (1, 11):
    multiplicación = numero * numeroTabla
    print(numero, "x", numeroTabla, "=", multiplicación)