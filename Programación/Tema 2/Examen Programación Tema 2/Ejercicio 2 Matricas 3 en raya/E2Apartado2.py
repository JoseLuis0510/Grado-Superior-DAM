#Apartado 2

gana_por_fila = [["X", "X", "X"],
                 ["-", "0", "0"],
                 ["-", "-", "0"]]
gana_por_columna = [["X", "0", "-"],
                    ["X", "0", "-"],
                    ["X", "-", "-"]]

def crear_tablero ():
    matriz = [[],
              [],
              []]
    barrita = "-"
    for i in range (len(matriz)):
        fila = matriz[i]
        for j in range (3):
            fila.append(barrita)
    print(matriz)
    return matriz

def mostrar_tablero(t):
    filaPrint = ""
    for i in range (len(t)):
        fila = t[i]
        for j in range (len(fila)):
            filaPrint = filaPrint + fila[j]
        print(filaPrint)
        filaPrint = ""

def colocar (t, fila, columna, ficha):
    colocado = False
    if t[fila] < len(t) or t[fila][columna] < len(t[fila]):
        if t[fila][columna] == "-":
            t[fila][columna] == ficha
            colocado = True
    return colocado

#    colocado = True
#    if t[fila][columna] == "-" and (t[fila] < len(t) or t[fila][columna] < len(t[fila])) and colocado:
#            t[fila][columna] == ficha
#            colocado = True
#            print(colocado)
#    elif t[fila][columna] != "-" and not colocado:
#        colocado = False
#        print(colocado)
#        print("Ocupada")
#    elif t[fila] < len(t) or t[fila][columna] < len(t[fila]) and not colocado:
#        colocado = False
#        print(colocado)
#        print("Fuera")
#
#    barrita = "-"
#    for i in range (len(t)):
#        fila = t[i]
#        for j in range (3):
#            fila.append(barrita)