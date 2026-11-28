num = int(input("Dame un nº:"))
numDigitos = 0
if num <0:
    num = num * -1
if num == 0:
    numDigitos = 1
else: 
    while num !=0:
        numDigitos = numDigitos + 1
        num = num // 10
print (numDigitos)

#Segunda version más facil:
num1 = input("Dame un nº:")
numDig = len(num1)
print(numDig)