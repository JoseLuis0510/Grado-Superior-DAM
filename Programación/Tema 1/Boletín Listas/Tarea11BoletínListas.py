tamañoLista = int(input("Dime el tamaño de tu lista:"))
lista = []
for i in range (tamañoLista):
    numero = int(input("Ingrese un número para la lista: "))
    lista.append(numero)

numero = int(input("Dime un nº:"))
while numero >= len(lista) or numero < 0:
    numero = int(input("Dime un nº:"))

subLista1 = lista[len(lista)-numero : len(lista)]
subLista2 = lista[0: len(lista)-numero]
print(subLista1)
print(subLista2)
listaSalida = subLista1 + subLista2
print(listaSalida)