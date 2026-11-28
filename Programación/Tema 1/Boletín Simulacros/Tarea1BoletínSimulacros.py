lista = []
for i in range (0, 3):
    num = int(input("Dime num:"))
    lista.append(num)
while lista[0] != 0 or lista[1] != 0 or lista[2] != 0:
    print(lista)
    if lista[0] > lista[1] > lista[2]:
        print("decreciente")
    elif lista[0] < lista[1] < lista[2]:
        print("creciente")
    else:
        print("desordenado")
    lista = []
    for i in range (0, 3):
        num = int(input("Dime num:"))
        lista.append(num)
print("Fin")