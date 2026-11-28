import random
lista=[]
listaCuadrados=[]
listaCubos=[]
for i in range (20):
    numero = random.randint (0, 100)
    lista.append(numero)
    listaCuadrados.append(lista[i]**2)
    listaCubos.append(lista[i]**3)
print("Lista de números aleatorios:", lista)
print("Lista de cuadrados:", listaCuadrados)
print("Lista de cubos:", listaCubos)

for i in range (0, len(lista)):
    listaColumnas=[]
    listaColumnas.append(lista[i])
    listaColumnas.append(listaCuadrados[i])
    listaColumnas.append(listaCubos[i])
    print(listaColumnas)