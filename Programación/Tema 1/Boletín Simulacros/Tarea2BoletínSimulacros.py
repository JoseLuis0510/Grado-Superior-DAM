lista = []
for i in range (0, 3):
    num = int(input("Dime num:"))
    lista.append(num)
while lista[0] != 0 and lista[1] != 0 and lista[2] != 0:
    creciente = True
    decreciente = True
    posicion = 0
    for posicion in range (len(lista)-1):
            if lista[posicion] >= lista[posicion+1]:
                creciente = False
            if lista[posicion] <= lista[posicion+1]:
                decreciente = False
    if creciente:
        print("creciente")
    elif decreciente:
        print("decreciente")
    else:
        print("desordenado")
    lista = []
    for i in range (0, 3):
        num = int(input("Dime num:"))
        lista.append(num)
print("Fin")

#preguntar dudas sobre esta tarea