# Apartado 1

def buscaRegalo(carta, nombre):
    cartaLista = []
    if carta != "":
        cartaLista = carta.split(";")
        for i in range (len(cartaLista)):
            cartaLista[i] = cartaLista[i].split(":")   
    regalo = "No está en la lista"
    i = 0
    encontrado = False
    if carta != "":
        while not encontrado and i < len(cartaLista):
            if cartaLista[i][0] == nombre:
                encontrado = True
            else:
                i = i +1
        if encontrado:
            regalo = cartaLista[i][1]
    return regalo

carta = "ana:bici;luis:balon;marta:bici;omar:libro"
catalogo = "bici,balon,puzle,libro,patines,consola"
grupo = ["ana", "marta", "eva"]

print (carta)
print (catalogo)
print (grupo)

assert buscaRegalo(carta, "luis") == "balon"
print(buscaRegalo(carta, "luis"))
assert buscaRegalo(carta, "omar") == "libro"
print(buscaRegalo(carta, "omar"))
assert buscaRegalo(carta, "eva") == "No está en la lista"
print(buscaRegalo(carta, "eva"))
assert buscaRegalo("", "ana") == "No está en la lista"
print(buscaRegalo("", "ana"))