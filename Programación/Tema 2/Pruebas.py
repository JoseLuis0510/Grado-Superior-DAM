matriz = [
    [10, 20, 30, 40],  # fila 0
    [50, 60, 70, 80],  # fila 1
    [90, 15, 25, 35]   # fila 2
]

matriz = [[10, 20, 30, 40], [50, 60, 70, 80],  [90, 15, 25, 35]]

filaPrint = ""
for i in range(len(matriz)):
    for j in range(len(matriz[i])):
        fila = matriz[i]
        filaPrint = filaPrint + str(fila[j]) + " "
    print(filaPrint)
    filaPrint = ""

columnaPrint = ""
for i in range (len(matriz[0])):
    for j in range (len(matriz)):
        columna = matriz[j][i]
        columnaPrint = columnaPrint + str(columna) + " "
    print(columnaPrint)
    columnaPrint = ""