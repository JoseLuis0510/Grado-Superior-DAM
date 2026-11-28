lista = ["Andrea", 5, "Pedro", 6, "Lucía", 3]
lista[5] = 5 #modifico el valor de una posicion de una lista
lista[4] = "Lucia María"
print(lista[4], ":", lista[5])

numeroElementos = len(lista)
print(lista[numeroElementos-1]) #Contenido de la ultima posicion de la lista
print(numeroElementos-1) #Número de la última posición

lista.append("Amparo")
lista.append(6)
lista.append(["Amparo"])
print(lista)
print(len(lista))

nombres = ["Andrea","Lucia"]
notas = [6, 7]
nombres.append("Paco")
notas.append(5)

for posicion in range(len(nombres)):
    print(nombres[posicion], ":", notas[posicion])