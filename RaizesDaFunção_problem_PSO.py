import pyswarms as ps
import numpy as np

def aptidao(enxame):
    resultados = []
    for individuo in enxame:
        x, y, z = individuo
        erro = x**2 + y**2 + z**2
        resultados.append(erro)
    return np.array(resultados)

opcoes = {'c1': 1.5, 'c2': 1.5, 'w': 0.7}
limites = (np.full(3, -10), np.full(3, 10))

pso = ps.single.GlobalBestPSO(n_particles=30,
                               dimensions=3,
                               options=opcoes,
                               bounds=limites)

melhor_erro, melhor_ponto = pso.optimize(aptidao, iters=150)

print(melhor_ponto)
print("erro:", melhor_erro)