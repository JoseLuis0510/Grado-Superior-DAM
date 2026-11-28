def cuentaAes (listaPalabras):
    contadorAes = 0
    for palabra in listaPalabras:
        for letra in palabra:
            if letra == "a":
                contadorAes = contadorAes + 1
    return contadorAes

nombre = input("Dime tu nombre:").lower()
apellido1 = input("Dime tu 1er apellido:").lower()
apellido2 = input("Dime tu 2o apellido:").lower()
lista = []
lista.append(nombre)
lista.append(apellido1)
lista.append(apellido2)
resultado = cuentaAes(lista)
print ("Hay", resultado, "a.")