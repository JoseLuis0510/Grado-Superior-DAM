listaAnimales = ["elefante", "gato", "perro", "pájaro", "cobaya"]
animalElegido = input("Dime un animal:")
noEncontrado = True
posicion = 0
while noEncontrado and posicion < len(listaAnimales):
    if listaAnimales[posicion] == animalElegido:
        noEncontrado = False
    else:
        posicion = posicion + 1  
if not noEncontrado:
    print("El", listaAnimales[posicion], "está en la lista")  
else:
    print("El", animalElegido, "NO está en la lista")