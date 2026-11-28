lista = []
for i in range (10):
    numero = int(input("Ingrese un número: "))
    lista.append(numero)

minimo = lista [0]
for i in range (1, len(lista)):
    if lista[i] < minimo:
        minimo = lista[i]
print("Minimo:", minimo)

maximo = lista [0]
for i in range (1, len(lista)):
    if lista[i] > maximo:
        maximo = lista[i]
print("Maximo:", maximo)