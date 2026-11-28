valorPedido = float (input("Importe del pedido"))
cuponActivo = bool(input("¿El cupón etá activo? Dime SI/NO"))

if valorPedido > 20 and cuponActivo :
    print("Se aplica 10% de descuento")
else:
    print("No se aplica")
