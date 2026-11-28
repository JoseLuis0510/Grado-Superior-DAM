gastos = float(input("Dime el gasto"))
tieneSuscriciónPlus = input ("¿Tiene Plus?")
noCobraGastosEnvío = True
if gastos >= 35 or tieneSuscriciónPlus == "Si" :
    noCobraGastosEnvío = True
else:
    noCobraGastosEnvío = False

print(noCobraGastosEnvío) 