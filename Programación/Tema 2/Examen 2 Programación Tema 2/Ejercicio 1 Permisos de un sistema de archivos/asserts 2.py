def calculaPermisosATexto (filaPermisos):
    cadena = ""
    for i in range (len(filaPermisos)):
        cadena = cadena + filaPermisos[i]
    return cadena

recursos = ["informe.txt", "web", "backup"]
permisos = [
    ["r", "w", "-"], #permiso para inofrme.txt
    ["r", "w", "x"], #web
    ["r", "-", "-"] #backup
]

def ejecutaLs (permisos, recursos):
    for i in range (len(recursos)):
        cadena = calculaPermisosATexto(permisos[i])
        print (cadena, recursos[i])

assert calculaPermisosATexto(permisos[0]) == "rw-"
print(calculaPermisosATexto(permisos[0]))
assert calculaPermisosATexto(permisos[1]) == "rwx"
print(calculaPermisosATexto(permisos[1]))
assert calculaPermisosATexto(["-", "-", "-"]) == "---"
print(calculaPermisosATexto(["-", "-", "-"]))

ejecutaLs (permisos, recursos)