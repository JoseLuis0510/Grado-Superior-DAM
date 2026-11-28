lista = ["elefante", "gato", "perro", "pájaro", "cobaya"]
print(lista[0:len(lista)-2])
print(lista[1:len(lista)-1])
print(lista[1:len(lista)-2] == lista[1]) #"[gato]" == "gato" = False

print(lista[0:len(lista)])
print(lista[:])
print(lista[-1])
print(lista[-len(lista)])
print(lista[-len(lista):])
print(lista[:len(lista)])
print(lista[len(lista)-1])