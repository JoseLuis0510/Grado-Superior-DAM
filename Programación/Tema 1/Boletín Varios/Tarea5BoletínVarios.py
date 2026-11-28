numero = int(input("Dime un nº:"))
numeroPotencia = int(input("Dime el nº al que quieras elevar el anterior:"))
calculo = 1
while numero < 0 or numeroPotencia < 0:
    numero = int(input("Dime un nº:"))
    numeroPotencia = int(input("Dime el nº al que quieras elevar el anterior:"))
    for i in range (numeroPotencia):
        calculo = calculo * numero
        print(calculo)