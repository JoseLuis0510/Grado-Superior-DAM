puedeEntrar = True 
estáAbierto = int(input("Qué hora es?"))
tenerCuota = input("Tiene cuota? S/N")
tenerReserva = input ("Tiene reserva? S/N")
if estáAbierto >= 7 and estáAbierto < 22 and tenerCuota == "S" and tenerReserva == "S" :
    puedeEntrar = True
else:
    puedeEntrar = False
