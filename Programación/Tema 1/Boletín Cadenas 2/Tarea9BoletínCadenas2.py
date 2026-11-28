numero = input("Introduce un número: ")
numeroSeparado = ""
for i in range (len(numero), -1, -3): 
    numeroSeparado = "." + numero[i:i-3:-1]

print("El número separado es:", numeroSeparado)