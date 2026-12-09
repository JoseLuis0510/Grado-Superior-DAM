def calculaValorNumericoChmod(filaPermisos):
    numeroPermiso = 0
    cadenaTemporal = ""
    for i in range (len(filaPermisos)):
        cadenaTemporal = filaPermisos[i]
        if cadenaTemporal == "r":
            numeroPermiso = numeroPermiso + 4
        elif cadenaTemporal == "w":
            numeroPermiso = numeroPermiso + 2
        elif cadenaTemporal == "x":
            numeroPermiso = numeroPermiso + 1
    return numeroPermiso

def muestraValorNumerico(permisos, recursos):
    posicionRecurso = int(input("Introduzca la posición del recurso:"))
    while posicionRecurso >= len(recursos) or posicionRecurso < 0:
            posicionRecurso = int(input("Introduzca la posición del recurso:"))
    recurso = recursos [posicionRecurso]
    numPermiso = calculaValorNumericoChmod(permisos[posicionRecurso])
    print (recurso, ":", numPermiso)


recursos = ["informe.txt", "web", "backup"]
permisos = [
    ["r", "w", "-"], #permiso para inofrme.txt
    ["r", "w", "x"], #web
    ["r", "-", "-"] #backup
]

assert calculaValorNumericoChmod(permisos[0]) == 6
print (calculaValorNumericoChmod(permisos[0]))
assert calculaValorNumericoChmod(permisos[1]) == 7
print (calculaValorNumericoChmod(permisos[1]))
assert calculaValorNumericoChmod(permisos[2]) == 4
print (calculaValorNumericoChmod(permisos[2]))
assert calculaValorNumericoChmod(["-", "-", "x"]) == 1
print (calculaValorNumericoChmod(["-", "-", "x"]))

muestraValorNumerico (permisos, recursos)