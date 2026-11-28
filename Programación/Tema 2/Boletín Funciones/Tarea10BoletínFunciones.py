def pasarHoras (numSegIniciales):
    horas = numSegIniciales // 3600
    return horas

def pasarMinutos (numSegIniciales):
    numHor = pasarHoras(numSegIniciales)
    numSegRestantes = numSegIniciales - (numHor*3600) # Tambien puedo poner numSeginiciales = numSegIniciales - (numHor*3600)
    minutos = numSegRestantes // 60 #imagina que da 4 minutos y sobran 100
    numSegRestantes = numSegRestantes - (minutos*60)
    if numSegRestantes > 60:
        while numSegRestantes > 60:
            minutos = minutos + 1
            numSegRestantes = numSegRestantes - 60
    return [minutos, numSegRestantes]

def pasarSegundos (numSegIniciales):
    segundos = pasarMinutos(numSegIniciales)[1]
    return segundos

def pasarHorasMinutosYSegundos (numSegIniciales):
    horasFinal = pasarHoras(numSegIniciales)
    minutosFinal = pasarMinutos(numSegIniciales)[0]
    segundosFinal = pasarSegundos(numSegIniciales)
    return [segundosFinal, minutosFinal, horasFinal]

numeroSegundosQueDoy = int(input("Dime el nº de segundos:"))
resultado = []
resultado = pasarHorasMinutosYSegundos(numeroSegundosQueDoy)
print("Los segundos son:", resultado[0], ", los minutos son:", resultado[1], "y las horas son:", resultado[2])

#Mirar en casa