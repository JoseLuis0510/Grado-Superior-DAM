premium = input("Tiene premium?")
tiempoanuncio = int(input("Cuanto tiempo ha pasado?"))
if premium == "No" and anuncio >= 30 :
    print("Se reproduce un anuncio")
else:
    print("No se reproduce")
print("Fin")