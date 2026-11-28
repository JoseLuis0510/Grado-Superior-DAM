grupo1 = input("Dime el grupo (A, B, AB, 0):").upper()
grupo2 = input("Recibe de (A, B, AB, 0):").upper()
if grupo1 == "A" and (grupo2 == "A" or grupo2 == "0"):
    print("Compatible")
elif grupo1 == "B" and (grupo2 == "B" or grupo2 == "0"):
    print("Compatible")
elif grupo1 == "AB" and (grupo2 == "A" or grupo2 == "B" or grupo2 == "AB" or grupo2 == "0"):
    print("Compatible")
elif grupo1 == "0" and grupo2 == "0":
    print("Compativle")
else:
    print("Incompatible")