#Apartado 1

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

mostrar_tablero(gana_por_fila)
mostrar_tablero(crear_tablero())