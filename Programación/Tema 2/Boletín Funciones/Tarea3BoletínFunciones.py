def calculaTemperaturaMedia (temMax, temMin):
    temperaturaMedia = (temMax + temMin) / 2
    return temperaturaMedia

temperaturaMax = int(input("Dime la temperatura máxima:"))
temperaturaMin = int(input("Dime la temperatura mínima:"))
resultado = calculaTemperaturaMedia(temperaturaMax, temperaturaMin)
print(resultado, "ºC")