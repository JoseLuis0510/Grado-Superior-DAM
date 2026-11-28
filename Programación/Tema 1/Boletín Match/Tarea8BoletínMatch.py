print("Calculadora")
calculo = str(input("Introduzca + para sumar."
                    "Introduzca - para restar."
                    "Introduzca * para multiplicar."
                    "Introduzca / para dividir."))
numero1 = int(input("Introduzca el primer número"))
numero2 = int(input("Introduzca el segundo número"))
match calculo:
    case "+" :
        print(numero1 + numero2)
    case "-" :
        pregunta = input("Qué numero va primero? Primero/Segundo")
        if pregunta == "Primero":
            print(numero1-numero2)
        elif pregunta == "Segundo":
            print(numero2-numero1)
        else:
            print("Error")
    case "*" :
        print(numero1*numero2)
    case "/" :
        pregunta = input("Qué numero va primero? Primero/Segundo")
        if pregunta == "Primero":
            print(numero1/numero2)
        elif pregunta == "Segundo":
            print(numero2/numero1)