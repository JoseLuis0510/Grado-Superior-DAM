cadena = "12345"
resultado = ""

numeroDelPrincipio = input("Dame un número para poner en el principio:")
resultado = numeroDelPrincipio + cadena

print(resultado)

numeroDelFinal = input("Dame un número para poner en el final:")
n = int(input("Dame el numero de veces que quieres que se repita:"))
resultado = resultado + numeroDelFinal * n

print(resultado)