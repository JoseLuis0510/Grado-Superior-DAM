ventas = [
    ["Portátil", 150, 799.99, 4.5],
    ["Smartphone", 250, 599.99, 4.3],
    ["Auriculares", 400, 49.99, 4.0],
    ["Tablet", 120, 299.99, 3.9],
    ["Monitor", 180, 199.99, 4.2],
    ["Smartwatch", 220, 149.99, 4.1],
    ["Teclado mecánico", 300, 89.99, 4.4],
    ["Ratón gaming", 350, 59.99, 4.0],
    ["Cámara digital", 90, 999.99, 4.6],
    ["Consola", 200, 399.99, 4.7]]

def calcular_ingresos(ventas, nombreProducto):
    total = 0
    fila = getProducto(ventas, nombreProducto)
    if fila != []:
        total = fila[1]*fila[2]
    return total

def getProducto(ventas, nombreProducto):
    listaProducto = []
    i = 0
    encontrado = False
    while not encontrado and i < len(ventas):
        if ventas[i][0] == nombreProducto:
            encontrado = True
        else:
            i = i +1
    if encontrado:
        listaProducto = ventas[i]
    return listaProducto

def producto_destacado(ventas, nombreProducto):
    fila = getProducto(ventas, nombreProducto)
    nota = False
    if fila != []:
        if fila[3] >= 4.2:
            nota = True
    return nota

def getProductosDestacados(ventas):
    listaProductoDestacados = []
    i = 0
    while i < len(ventas):
        filaDestacada = ventas[i]
        if filaDestacada[3] >= 4.2:
            listaProductoDestacados.append(filaDestacada)
        i = i +1
    return listaProductoDestacados

def tieneMayorIngreso(ventas, nombreProducto1, nombreProducto2):
    mayorIngreso = False
    ingreso1 = calcular_ingresos(ventas, nombreProducto1)
    ingreso2 = calcular_ingresos(ventas, nombreProducto2)
    if ingreso1 > ingreso2:
        mayorIngreso = True
    return mayorIngreso

def calcular_ingresosTotales(ventas):
    total = 0
    i = 0
    while i < len(ventas):
        fila = ventas[i]
        ingreso = fila[1]*fila[2]
        total = total + ingreso
        i = i + 1
    return total

nombre1 = input("Dime el 1er nombre del producto:")
nombre2 = input("Dime el 2do nombre del producto:")

lista = getProducto(ventas, nombre1)
print(lista)

total = calcular_ingresos(ventas, nombre1)
print(total)

esDestacado = producto_destacado(ventas, nombre1)
print(esDestacado)
assert esDestacado

listaDestacados = getProductosDestacados(ventas)
print(listaDestacados)

esMayorIngreso = tieneMayorIngreso(ventas, nombre1, nombre2)
print(esMayorIngreso)
assert esMayorIngreso

ingresosTotales = calcular_ingresosTotales(ventas)
print(ingresosTotales)
assert ingresosTotales == 612977.4

print("fin")