#Apartado 3

sindicatos = ["CCOO", "UGT", "CSIF", "USTEA"]
votos = [120, 95, 80, 60]

def mas_votado (listaSindicatos, listaVotos):
    listaMásVotado = [[0],[0]]
    listaSindicatosUsar = listaSindicatos
    listaVotosUsar = listaVotos
    votosMax = 0
    sindicatoMax = ""
    j = 0
    votosMax = listaVotosUsar[0]
    sindicatoMax = listaSindicatosUsar[0]
    while j < len(listaVotosUsar):
        if votosMax < listaVotosUsar[j]:
            votosMax = listaVotosUsar[j]
            sindicatoMaxMax = listaSindicatosUsar[j]
        j += 1
    listaMásVotado[0][0] = sindicatoMax           
    listaMásVotado[1][0] = votosMax
    print("Sindicato más votado:", listaMásVotado[0][0], "(", listaMásVotado[1][0], "votos )")
    listaVotosUsar.remove(votosMax)
    listaSindicatosUsar.remove(sindicatoMax)

mas_votado(sindicatos, votos)
