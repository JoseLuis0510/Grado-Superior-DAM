import random
aleatorio1 = random.randint (1,6)
aleatorio2 = random.randint (1,6)
numerosuma = int(input("Adivina la suma:"))
while aleatorio1+aleatorio2 != numerosuma:
    numerosuma = int(input("Intentalo otra vez:"))
print("Enhorabuena")