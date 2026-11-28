def estaOrdenadaAscendemente (lista):
    ascendiente = True
    i = 0
    while ascendiente and i < len(lista)-1:
        if lista[i] <= lista[i+1]:
            i += 1
        else:
            ascendiente = False
    return ascendiente

lista = [1, 2, 3, 2, 4, 5]
resultado = estaOrdenadaAscendemente(lista)
print(resultado)