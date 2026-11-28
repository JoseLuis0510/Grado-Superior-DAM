enviarDinero = True
importe = float(input("Dime importe"))
importeyaenviado = float (input("Dime el importe que hoy ya has enviado"))
importetotal = importe + importeyaenviado
if importe >= 0.5 and importe <= 1000 and importeyaenviado <= 2000 and importetotal != 2000 :
    enviarDinero = True
else:
    enviarDinero = False
print (enviarDinero)