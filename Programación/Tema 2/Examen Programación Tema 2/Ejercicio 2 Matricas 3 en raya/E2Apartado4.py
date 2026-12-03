#Apartado 4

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

def fila_completa(t, ficha):
    hay3Raya = False
    i = 0
    while not hay3Raya and i < len(t):
        hayFicha = True
        j = 0
        while hayFicha and j < len(t):
            if t[i][j] != ficha:
                hayFicha = False
            else:
                j = j + 1
        i = i + 1
    if i == len(t):
        hay3Raya = True
    return hay3Raya

def columna_completa(t, ficha):
    hay3Raya = False
    i = 0
    while not hay3Raya and i < len(t):
        hayFicha = True
        j = 0
        while hayFicha and j < len(t):
            if t[j][i] != ficha:
                hayFicha = False
            else:
                j = j + 1
        i = i + 1
    if i == len(t):
        hay3Raya = True
    return hay3Raya