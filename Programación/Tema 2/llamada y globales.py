#las sumas de los print deberia de ser una variable resultado pa guardar la suma en otra variable

def suma(numero_1, numero_2):
    resultado = numero_1 + numero_2
    return resultado
print(suma("cadena ", "de texto"))

def suma(numero_1, numero_2):
    resultado = int(numero_1) + int(numero_2)
    return resultado
print(suma(44, "22"))
print(suma(13, 9))
print(suma("40", 3))
print(suma("7", "3"))
print(suma(suma(55,2),3))

def suma(numero_1, numero_2 = 6):
    resultado = numero_1 + numero_2
    return resultado
print(suma(20)) #mismo que print(suma(20, 6))

def suma(numero_1, numero_2 = 6):
    resultado = numero_1 + numero_2
    print(res)
    print("Hola")
    return resultado

res = 0 #se esta usando una variable global, ya que esta fuera de la def, mejor no usarlas
res = suma(20, 30)
print(res)
res2 = suma(20)
print(res2)