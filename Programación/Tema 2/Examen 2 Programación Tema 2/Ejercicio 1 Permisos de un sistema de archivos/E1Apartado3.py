# Apartado 3

def muestraMenu():
    
    opcion = ""

    while opcion != "exit":
        print("===GESTIÓN DE PERMISOS===")
        print("Escriba una de estas palabras para ejecutar las siguientes opciones:")
        print("ls Para ver los permisos de todos los recursos")
        print("num Para ver el valor numérico de un recurso")
        print("chmod Para cambiar los permisos de un recurso")
        print("exit Si deseas salir y terminar el programa")

        opcion = input("Dime una de las opciones:").lower()

        while opcion != "ls" and opcion != "num" and opcion != "chmod" and opcion != "exit":
            print("comando no reconocido")
            print("===GESTIÓN DE PERMISOS===")
            print("Escriba una de estas palabras para ejecutar las siguientes opciones:")
            print("ls Para ver los permisos de todos los recursos")
            print("num Para ver el valor numérico de un recurso")
            print("chmod Para cambiar los permisos de un recurso")
            print("exit Si deseas salir y terminar el programa")

            opcion = input("Dime una opcion correcta:").lower()

        match opcion:
            case "ls":
                print("Listando permisos")
                ejecutaLs(permisos, recursos)
            case "num":
                print("Calculando valor numérico")
                muestraValorNumerico(permisos, recursos)
            case "chmod":
                print("Cambiando permisos")

def calculaPermisosATexto (filaPermisos):
    cadena = ""
    for i in range (len(filaPermisos)):
        cadena = cadena + filaPermisos[i]
    return cadena

def ejecutaLs (permisos, recursos):
    for i in range (len(recursos)):
        cadena = calculaPermisosATexto(permisos[i])
        print (cadena, recursos[i])
        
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

muestraMenu()
print("Fin del programa")

#los asserts de este apartado están en su propio .py