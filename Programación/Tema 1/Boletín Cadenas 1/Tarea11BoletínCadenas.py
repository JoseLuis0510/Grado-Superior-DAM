cadena = "12345"
resultado = ""

numeroDelPrincipio = input("Dame un número para poner en el principio:")
n = int(input("Dame el numero de veces que quieres que se repita:"))
resultado = numeroDelPrincipio * n + cadena 

print(resultado)

numeroDelFinal = input("Dame un número para poner en el final:")
resultado = resultado + numeroDelFinal

print(resultado)