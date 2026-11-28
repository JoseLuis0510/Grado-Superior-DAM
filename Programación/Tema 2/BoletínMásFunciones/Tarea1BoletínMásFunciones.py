def listaInverso ():
    numeroDeVeces = int(input("Dime el numero de nºs que quieres meter:"))
    lista = []
    for i in range (numeroDeVeces):
        numero = int(input("Dime un nº:"))
        lista.insert(0, numero)
    return lista
print(listaInverso())