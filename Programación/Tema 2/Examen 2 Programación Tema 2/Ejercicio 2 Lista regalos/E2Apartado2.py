# Apartado 2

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

def cuentaRegalo(carta, grupo, regalo):
    numVecesHanPedido = 0

    cartaLista = []
    if carta != "":
        cartaLista = carta.split(";")
        for i in range (len(cartaLista)):
            cartaLista[i] = cartaLista[i].split(":")
    regaloGrupo = []
    for i in range (len(cartaLista)):
        if cartaLista[i][0] in grupo:
            regaloGrupo.append(cartaLista[i][1])

    for i in range (len(regaloGrupo)):
        if regaloGrupo[i] == regalo:
            numVecesHanPedido = numVecesHanPedido + 1
    return numVecesHanPedido
        
carta = "ana:bici;luis:balon;marta:bici;omar:libro"
catalogo = "bici,balon,puzle,libro,patines,consola"
grupo = ["ana", "marta", "eva"]

assert cuentaRegalo(carta, grupo, "bici") == 2
print(cuentaRegalo(carta, grupo, "bici"))
assert cuentaRegalo(carta, grupo, "libro") == 0
print(cuentaRegalo(carta, grupo, "libro"))
assert cuentaRegalo(carta, ["omar", "luis"], "libro") == 1
print(cuentaRegalo(carta, ["omar", "luis"], "libro"))
assert cuentaRegalo(carta, [], "bici") == 0
print(cuentaRegalo(carta, [], "bici"))