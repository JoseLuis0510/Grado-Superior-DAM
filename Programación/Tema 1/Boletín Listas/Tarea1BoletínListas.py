listaAnimales = ["elefante", "gato", "perro", "pájaro", "cobaya"]
animalElegido = input("Dime un animal:")
encontrado = False
posicion = 0
while not encontrado and posicion < len(listaAnimales):
    if listaAnimales[posicion] == animalElegido:
        encontrado = True
    else:
        posicion = posicion + 1  
if encontrado:
    print("El", listaAnimales[posicion], "está en la lista")  
else:
    print("El", animalElegido, "NO está en la lista")