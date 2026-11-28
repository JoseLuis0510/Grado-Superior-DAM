def calculaSubcadena (cadena, posInicio, posFin):
    print("Llamo a calculaSubcadena")
    subcadena = cadena[posInicio : posFin+1]
    print(subcadena)

cadena = input("Dime una cadena:")
while len(cadena) < 4:
    cadena = input("Dime una cadena:")

numero = int(input("Dime un nº:"))

if numero % 2 == 0:
    calculaSubcadena(cadena, 2, 4)
elif numero % 3 == 0:
    calculaSubcadena(cadena, 1, 2)
elif numero % 7 == 0:
    calculaSubcadena(cadena, 0, 3)
