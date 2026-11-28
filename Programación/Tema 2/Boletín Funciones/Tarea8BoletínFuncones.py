from math import pi

def calculaArea (radio):
    area = 0
    area = (radio ** 2) * pi
    return area

def calculaPerimetro (radio):
    perimetro = 0
    perimetro = 2 * pi * radio
    return perimetro


def calculaAreaYPerimetro(radio):
    perimetro = calculaPerimetro(radio)
    area = calculaArea(radio)
    return [perimetro, area]

radioEntrada = int(input("Dame el radio de la circunferencia: "))
resultado = []
resultado = calculaAreaYPerimetro(radioEntrada)
print("El perimetro es:", resultado[0])
print("El area es:", resultado[1])