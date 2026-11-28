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