def recibirListaCadenas():
    cadena = input("Dime una cadena:")
    lista = cadena.split()
    return lista

def sinCadenasNoRepetidas(lista):
    listaSinRepetir = []
    for i in range (len(lista)):
        while lista[i] not in listaSinRepetir:
            listaSinRepetir.append(lista[i])
    return listaSinRepetir

resultado = sinCadenasNoRepetidas(recibirListaCadenas())
print(resultado)