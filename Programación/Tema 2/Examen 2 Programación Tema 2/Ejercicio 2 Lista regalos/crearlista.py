carta = "ana:bici;luis:balon;marta:bici;omar:libro"
catalogo = "bici,balon,puzle,libro,patines,consola"
grupo = ["ana", "marta", "eva"]

cartaLista = carta.split(";")
for i in range (len(cartaLista)):
    cartaLista[i] = cartaLista[i].split(":")

catalogoLista = catalogo.split(",")

print (cartaLista)
print (catalogo)
print (grupo)