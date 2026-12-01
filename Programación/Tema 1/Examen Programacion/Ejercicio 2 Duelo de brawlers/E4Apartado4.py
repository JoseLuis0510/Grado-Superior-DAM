# Apartado 4
brawler1 = (input("Dime el 1er brawler:"))
tipo1 = (input("Dime el tipo del 1er brawler, tanque o normal (T o N):")).upper()
while tipo1 != "T" and tipo1 != "N":
    tipo1 = (input("Tiene que ser tanque o normal (T o N):")).upper()
vida1 = int(input("Dime la vida del 1er brawler:"))
vidaInicial1 = vida1
daño1 = int(input("Dime el daño por ataque del 1er brawler:"))
print("=========================================")
brawler2 = (input("Dime el 2o brawler:"))
tipo2 = (input("Dime el tipo del 2o brawler, tanque o normal (T o N):")).upper()
while tipo2 != "T" and tipo2 != "N":
    tipo2 = (input("Tiene que ser tanque o normal (T o N):")).upper()
vida2 = int(input("Dime la vida del 2o brawler:"))
vidaInicial2 = vida2
daño2 = int(input("Dime el daño por ataque del 2o brawler:"))

if tipo1 == "T":
    print ("Brawler 1:", brawler1, "(Tanque)", "-", "Vida:", vida1, "-", "Daño:", daño1)
elif tipo1 == "N":
    print ("Brawler 1:", brawler1, "(Normal)", "-", "Vida:", vida1, "-", "Daño:", daño1)

if tipo2 == "T":
    print ("Brawler 2:", brawler2, "(Tanque)", "-", "Vida:", vida2, "-", "Daño:", daño2)
elif tipo2 == "N":
    print ("Brawler 2:", brawler2, "(Normal)", "-", "Vida:", vida2, "-", "Daño:", daño2)

if tipo1 == "N" and tipo2 == "N":
    daño1 = daño1
    daño2 = daño2
elif tipo1 == "T" and tipo2 == "N":
    daño1 = daño1
    daño2 = (daño2 * 80)//100
elif tipo1 == "N" and tipo2 == "T":
    daño1 = (daño1 * 80)//100
    daño2 = daño2
elif tipo1 == "T" and tipo2 == "T":
    daño1 = (daño1 * 80)//100
    daño2 = (daño2 * 80)//100

calculo1 = 1
calculo2 = 1
numAtaques1 = 0
numAtaques2 = 0
while calculo1 < vida2:
    numAtaques1 = numAtaques1 + 1
    calculo1 = daño1 * numAtaques1
    
while calculo2 < vida1:
    numAtaques2 = numAtaques2 + 1
    calculo2 = daño2 * numAtaques2
    

print(brawler1, "necesita:", numAtaques1, "ataques para derrotar a", brawler2)
print(brawler2, "necesita:", numAtaques2, "ataques para derrotar a", brawler1)

favorito = "" #aqui realmente no es necesario crear la variable pero por si acaso la hago
if numAtaques1 < numAtaques2:
    favorito = brawler1
    print("Favorito:", favorito)
elif numAtaques1 > numAtaques2:
    favorito = brawler2
    print("Favorito:", favorito)
elif numAtaques1 == numAtaques2:
    favorito = "Duelo igualado"
    print(favorito)

rondas = 1
while vida1 > 0 and vida2 > 0:
    if rondas % 3 != 0:
        vida2 = vida2 - daño1
        if vida2 > 0:
            vida1 = vida1 - daño2
        
        if vida1 >= 0 and vida2 >= 0:
            print("Ronda:", rondas, "-->", brawler1, ":", vida1, "|", brawler2, ":", vida2)
        elif vida1 >= 0 and vida2 < 0:
            print("Ronda:", rondas, "-->", brawler1, ":", vida1, "|", brawler2, ":", 0)
        elif vida2 < 0 and vida2 >=0:
            print("Ronda:", rondas, "-->", brawler1, ":", 0, "|", brawler2, ":", vida2)

        rondas = rondas + 1

    elif rondas % 3 == 0:
        vida2 = vida2 - (daño1*2)
        if vida2 > 0:
            vida1 = vida1 - (daño2*2)
        
        if vida1 >= 0 and vida2 >= 0:
            print("Ronda:", rondas, "-->", brawler1, ":", vida1, "|", brawler2, ":", vida2)
        elif vida1 >= 0 and vida2 < 0:
            print("Ronda:", rondas, "-->", brawler1, ":", vida1, "|", brawler2, ":", 0)
        elif vida2 < 0 and vida2 >=0:
            print("Ronda:", rondas, "-->", brawler1, ":", 0, "|", brawler2, ":", vida2)

        rondas = rondas + 1

if vida1 > vida2:
    print("Gana", brawler1,"en la ronda", rondas-1)

    vidaRestante = (vida1/vidaInicial1)*100
    print("Vida restante de", brawler1, ":", vidaRestante, "%")

elif vida1 < vida2:
    print("Gana", brawler2,"en la ronda", rondas-1)

    vidaRestante = (vida2/vidaInicial2)*100
    print("Vida restante de", brawler2, ":", vidaRestante, "%")