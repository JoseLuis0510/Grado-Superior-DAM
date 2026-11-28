def ConvertirEspaciado (textoEspaciado):
    textoConvertido = ""
    for i in range (len(textoEspaciado)):
        if textoEspaciado[i] != " ": #esto sirve para que si hay un espacio en blanco no sume otro
            textoConvertido = textoConvertido + textoEspaciado[i] + " "
    return textoConvertido

texto = input("Dime un texto: ")
textoResultado = ConvertirEspaciado(texto)
print(textoResultado)