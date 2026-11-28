semana = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"]
print(semana[6])

import random
lista=[]
for i in range (5):
    numero = random.randint (0, 8)
    lista.append(numero)
print(lista)

multiplosde3=[]
for i in range (0, 61, 3):
    multiplosde3.append(i)
print(multiplosde3)

for i in range (1, 4):
    multiplosde3.append(semana[i])
print(multiplosde3)

listamultiplosde7=[]
suma = 0
while len(listamultiplosde7) < 11:
    listamultiplosde7.append(suma)
    suma = suma + 7
print(listamultiplosde7)

listamultiplosde7.insert(8, "programo")
print(listamultiplosde7)