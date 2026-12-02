# Apartado 1
brawler1 = (input("Dime el 1er brawler:"))
tipo1 = (input("Dime el tipo del 1er brawler, tanque o normal (T o N):")).upper()
while tipo1 != "T" and tipo1 != "N":
    tipo1 = (input("Tiene que ser tanque o normal (T o N):")).upper()
vida1 = int(input("Dime la vida del 1er brawler:"))
daño1 = int(input("Dime el daño por ataque del 1er brawler:"))
print("=========================================")
brawler2 = (input("Dime el 2o brawler:"))
tipo2 = (input("Dime el tipo del 2o brawler, tanque o normal (T o N):")).upper()
while tipo2 != "T" and tipo2 != "N":
    tipo2 = (input("Tiene que ser tanque o normal (T o N):")).upper()
vida2 = int(input("Dime la vida del 2o brawler:"))
daño2 = int(input("Dime el daño por ataque del 2o brawler:"))

if tipo1 == "T":
    print ("Brawler 1:", brawler1, "(Tanque)", "-", "Vida:", vida1, "-", "Daño:", daño1)
elif tipo1 == "N":
    print ("Brawler 1:", brawler1, "(Normal)", "-", "Vida:", vida1, "-", "Daño:", daño1)

if tipo2 == "T":
    print ("Brawler 2:", brawler2, "(Tanque)", "-", "Vida:", vida2, "-", "Daño:", daño2)
elif tipo2 == "N":
    print ("Brawler 2:", brawler2, "(Normal)", "-", "Vida:", vida2, "-", "Daño:", daño2)