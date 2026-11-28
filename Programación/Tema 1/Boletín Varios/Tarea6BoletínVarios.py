nombre = input ("Dime tu nombre:")
while nombre != "usuario1":
    nombre = input ("Dime tu nombre:")
if nombre == "usuario1":
    contraseña = input ("Dime la contraseña:")
    while contraseña != "inicio1234":
        contraseña = input ("Dime la contraseña:")
print ("Usuario logado correctamente")