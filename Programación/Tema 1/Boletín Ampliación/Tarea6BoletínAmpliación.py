puntos = int (input("Número de puntos"))
vidas = int (input("Número de vidas"))
pasar_de_nivel = True
if puntos >= 1000 and vidas >=1 :
    pasar_de_nivel = True
else:
    pasar_de_nivel = False
print(pasar_de_nivel)