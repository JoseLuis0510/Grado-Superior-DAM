codigoHttp = int (input())
match codigoHttp:
    case 400:
        mensajeError = "Bad Request"
    case 404:
        mensajeError = "Not found"
print(mensajeError)
