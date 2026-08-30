from pyeasyga import pyeasyga
import random

dados = [{'cor': 'verde', 'valor': 4, 'peso': 12},
         {'cor': 'cinza', 'valor': 2, 'peso': 1},
         {'cor': 'amarelo', 'valor': 10, 'peso': 4},
         {'cor': 'laranja', 'valor': 1, 'peso': 1},
         {'cor': 'azul', 'valor': 2, 'peso': 2}]

tamanho_populacao = 20
geracoes = 50

ag = pyeasyga.GeneticAlgorithm(dados,
                               population_size=tamanho_populacao,
                               generations=geracoes,
                               crossover_probability=0.9,
                               mutation_probability=0.3,
                               elitism=True,
                               maximise_fitness=True)

def criar_individuo(dados):
    return [random.randint(0, 4) for _ in dados]
ag.create_individual = criar_individuo

def aptidao(individuo, dados):
    dinheiro, peso = 0, 0
    for qtd, caixa in zip(individuo, dados):
        dinheiro += qtd * caixa['valor']
        peso += qtd * caixa['peso']
    if peso > 15:
        dinheiro = dinheiro - (peso - 15) * 5
    return max(dinheiro, 0)
ag.fitness_function = aptidao

def crossover(pai_1, pai_2):
    indice = random.randrange(1, len(pai_1))
    filho_1 = pai_1[:indice] + pai_2[indice:]
    filho_2 = pai_2[:indice] + pai_1[indice:]
    return filho_1, filho_2
ag.crossover_function = crossover

def mutacao(individuo):
    indice = random.randrange(len(individuo))
    individuo[indice] = random.randint(0, 4)
ag.mutate_function = mutacao

def roleta(populacao):
    total = sum(individuo.fitness for individuo in populacao)
    if total == 0:
        return random.choice(populacao)
    sorteio = random.uniform(0, total)
    acumulado = 0
    for individuo in populacao:
        acumulado += individuo.fitness
        if acumulado >= sorteio:
            return individuo
    return populacao[-1]
ag.selection_function = roleta

ag.run()
print(ag.best_individual())