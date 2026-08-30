import pyswarms as ps
import numpy as np

dados = [{'cor': 'verde', 'valor': 4, 'peso': 12},
         {'cor': 'cinza', 'valor': 2, 'peso': 1},
         {'cor': 'amarelo', 'valor': 10, 'peso': 4},
         {'cor': 'laranja', 'valor': 1, 'peso': 1},
         {'cor': 'azul', 'valor': 2, 'peso': 2}]

def aptidao(enxame, data):
    resultados = []
    for individuo in enxame:
        dinheiro, peso = 0, 0
        for gene, caixa in zip(individuo, data):
            qtd = round(gene)
            dinheiro = dinheiro + qtd * caixa['valor']
            peso = peso + qtd * caixa['peso']
        if peso > 15:
            dinheiro = dinheiro - (peso - 15) * 5
        resultados.append(dinheiro)
    return -np.array(resultados)

opcoes = {'c1': 1.5, 'c2': 1.5, 'w': 0.7}
limites = (np.zeros(len(dados)), np.full(len(dados), 4))

pso = ps.single.GlobalBestPSO(n_particles=20,
                               dimensions=len(dados),
                               options=opcoes,
                               bounds=limites)

melhor_custo, melhor_individuo = pso.optimize(aptidao, iters=50, data=dados)

melhor_individuo = [round(g) for g in melhor_individuo]
print(melhor_individuo)
print("dinheiro:", -melhor_custo)