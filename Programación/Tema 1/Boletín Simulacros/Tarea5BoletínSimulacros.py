dia = int(input("Dime dia:"))
mes = int(input("Dime mes:"))
año = int(input("Dime año:"))
bisiesto = año % 4 == 0 and año % 100 != 0 and año % 400 == 0
meses = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
mesesBisiestos = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

if bisiesto:
    calculo = 0
    for i in range (0, mes-1):
        calculo = calculo + mesesBisiestos[i]
    calculo = calculo + dia
else:
    calculo = 0
    for i in range (0, mes-1):
        calculo = calculo + meses[i]
    calculo = calculo + dia

print("El día del año es:", dia, "de", mes, "de", año)
if bisiesto:
    print("El año", año, "es bisiesto")
else:
    print("El año", año, "no es bisiesto")
print("Han pasado desde el 1 de enero:", calculo)