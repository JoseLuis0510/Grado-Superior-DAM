s = "123321"
capicua = True
posicion = 0
posMedia = len(s) // 2
while capicua and posicion < posMedia:
    if s[posicion] != s[len(s)-1 - posicion]:
        capicua = False
    posicion = posicion + 1

print ("Es capicuo", capicua)