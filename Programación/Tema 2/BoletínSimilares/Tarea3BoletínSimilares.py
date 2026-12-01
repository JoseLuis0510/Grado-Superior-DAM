def printLeeOpcMenu():
    opcion = ""
    numero = int(input("Dime el nº:"))

    while opcion != "5":
        print("1. Pasar decimal a binario")
        print("2. Pasar binario a decimal")
        print("3. Pasar decimal a hexadecimal")
        print("4. Pasar hexadecimal a decimal")
        print("5. Salir")

        opcion = input("Dime una de las opciones (1, 2, 3, 4, 5):").upper()

        while opcion != "1" and opcion != "2" and opcion != "3" and opcion != "4" and opcion != "5":
            print("Opción incorrecta")
            print("1. Pasar decimal a binario")
            print("2. Pasar binario a decimal")
            print("3. Pasar decimal a hexadecimal")
            print("4. Pasar hexadecimal a decimal")
            print("5. Salir")
            opcion = input("Elige una correcta (1, 2, 3, 4, 5):").upper()

        match opcion:
            case "1":
                resultado = decimalABinario(numero)
                print(resultado)

def decimalABinario (numero):
    numeroDividido = numero
    listaResto = []
    resto = 0
    while numeroDividido >= 1:
        resto = numeroDividido % 2
        numeroDividido = numeroDividido // 2
        listaResto.append(resto)
    listaRestoBien = ""
    for i in range (len(listaResto)-1, -1, -1):
        listaRestoBien = listaRestoBien + str(listaResto[i])
    return listaRestoBien


printLeeOpcMenu()
print("Saliendo")