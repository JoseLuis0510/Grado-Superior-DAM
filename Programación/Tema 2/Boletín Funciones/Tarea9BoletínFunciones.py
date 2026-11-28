def login (nombreU, contraseniaU, numIntentos):
    aceptar = False
    if numIntentos < 3:
        if nombreU == "usuario1" and contraseniaU == "asdasd":
            aceptar = True
        else:
            numIntentos = numIntentos + 1
    return [aceptar, numIntentos]

entrado = False
numVeces = 0
while entrado == False and numVeces < 3:
    usuario = input ("Dime el nombre de usuario:")
    contrasenia = input ("Dime la contraseña:")
    loguear = login(usuario, contrasenia, numVeces)
    entrado = loguear[0]
    numVeces = loguear[1]

if entrado:
    print("Has logueado")
else:
    print("No has podido loguear, fin")