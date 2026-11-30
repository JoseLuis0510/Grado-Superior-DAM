def construyeSinRepetidas (lista):
    listaSinRepetidas = []
    for palabra in lista:
        if palabra not in listaSinRepetidas:
            listaSinRepetidas.append(palabra)
    return listaSinRepetidas

lista = ["Hola", "Hola", "que", "tal", "Hola"]
resultado = construyeSinRepetidas(lista)
print(resultado)