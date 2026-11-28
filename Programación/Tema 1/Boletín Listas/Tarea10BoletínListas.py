lista = []
for i in range (15):
    numero = int(input("Ingrese un número: "))
    lista.append(numero)
ultimoElemento = lista[len(lista)-1]
listaSalida = lista[0:len(lista)-1]
listaSalida.insert(0, ultimoElemento)
print (listaSalida)