precio = float(input("Dime el precio del producto"))
suma = 0
while precio > 0:
    suma = suma + precio
    precio = float(input("Dime el precio del producto"))
print(suma)