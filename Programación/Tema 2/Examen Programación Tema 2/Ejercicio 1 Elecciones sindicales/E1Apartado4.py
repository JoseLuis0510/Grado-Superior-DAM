#Apartado 4

sindicatos = ["CCOO", "UGT", "CSIF", "USTEA", "ccoo", "CGT", "UGT"]
votos = [120, 95, 80, 60, 45, 30, 40]

def agrupar_votos (listaSindicatos, listaVotos):
    listaSindicatosUsar = listaSindicatos
    listaSMayus = []
    listaVotosUsar = listaVotos
    listaVMayus = []
    sindicatoMayuscula = ""
    for i in range (len(listaSindicatosUsar)):