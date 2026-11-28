temperatura = float(input("Lee temperatura sala:"))
if temperatura >26 :
    print("Aire")
elif temperatura <26 and temperatura >18:
    print("Ventilador")

if temperatura ==20 :
    print("Hace buena temperatura")
elif temperatura <16 :
    print("Calefacción")
else:
    print("Sin acciones")
