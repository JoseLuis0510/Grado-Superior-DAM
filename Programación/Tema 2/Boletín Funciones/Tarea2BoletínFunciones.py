def esMultiplo(num1, num2):
    if num1 % num2 == 0:
        print ("El 1er número es multiplo del 2o")
    elif num2 % num1 == 0:
        print ("El 2o número es multiplo del 1ero")
    return num1, num2

numero1 = int(input("Dime un nº:"))
numero2 = int(input("Dime un 2o nº:"))
print(esMultiplo(numero1, numero2))