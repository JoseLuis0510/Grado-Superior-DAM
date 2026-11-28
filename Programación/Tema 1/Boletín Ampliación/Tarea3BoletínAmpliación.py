bateria = int(input("cuanta batería tiene?"))
cargador = input("esta conectado el cragador? (Si/No)")
if bateria <= 20 and cargador == "No" :
    print("Se activa")
else:
    print("No se activa")