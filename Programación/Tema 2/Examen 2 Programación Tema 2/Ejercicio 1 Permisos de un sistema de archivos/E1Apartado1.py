# Apartado 1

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
            case "num":
                print("Calculando valor numérico")
            case "chmod":
                print("Cambiando permisos")

muestraMenu()
print("Fin del programa")