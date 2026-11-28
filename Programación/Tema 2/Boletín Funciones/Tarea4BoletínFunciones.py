def calculaTemperaturaMedia (temMax, temMin):
    temperaturaMedia = (temMax + temMin) / 2
    return temperaturaMedia

numDias = int(input("Dime el nº de días:"))
for i in range(1, numDias+1):
    temperaturaMax = int(input("Dime la temperatura máxima:"))
    temperaturaMin = int(input("Dime la temperatura mínima:"))
    resultado = calculaTemperaturaMedia(temperaturaMax, temperaturaMin)
    print("La temperatua media del dia", i, "es:", resultado , "ºC")

#2a version
def calculaTemperaturaMedia (temMax, temMin):
    temperaturaMedia = (temMax + temMin) / 2
    return temperaturaMedia

def pideYCalcula ():
    temperaturaMax = int(input("Dime la temperatura máxima:"))
    temperaturaMin = int(input("Dime la temperatura mínima:"))
    while temperaturaMax < temperaturaMin:
        temperaturaMax = int(input("Dime la temperatura máxima, debe ser mayor o igual a la mínima:"))
        temperaturaMin = int(input("Dime la temperatura mínima, debe ser menor o igual a la máxima:"))
    resultado = calculaTemperaturaMedia(temperaturaMax, temperaturaMin)
    return resultado 

numDias = int(input("Dime el nº de días:"))
for i in range(1, numDias+1):
    res = pideYCalcula()
    print(res)