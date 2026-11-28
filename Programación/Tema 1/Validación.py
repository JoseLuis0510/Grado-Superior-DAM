cadena = input("Dame una cadena que empiece por A:").upper()
letrasPermitidas = ["a", "A", "E"]
while cadena[0] not in letrasPermitidas:
    cadena = input("Dame una cadena que empiece por A:").upper()
print(cadena)