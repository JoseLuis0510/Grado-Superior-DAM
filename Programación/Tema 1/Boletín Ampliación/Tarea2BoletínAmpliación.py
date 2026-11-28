edadComprador = int(input("¿Qué edad tiene?"))
tieneAutorización = input("¿Tienes autorización? Si o No")
if edadComprador >= 16 or tieneAutorización =="Si" :
    print("Si puede")
else:
    print("No puede")