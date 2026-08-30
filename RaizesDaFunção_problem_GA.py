from pyeasyga import pyeasyga
import random

dados = [0, 0, 0]

ag = pyeasyga.GeneticAlgorithm(dados,
                               population_size=30,
                               generations=150,
                               crossover_probability=0.9,
                               mutation_probability=0.3,
                               elitism=True,
                               maximise_fitness=True)

def criar_individuo(dados):
    return [random.uniform(-10, 10) for _ in dados]
ag.create_individual = criar_individuo

def aptidao(individuo, dados):
    x, y, z = individuo
    erro = x**2 + y**2 + z**2
    return 1 / (1 + erro)
ag.fitness_function = aptidao

def crossover(pai_1, pai_2):
    indice = random.randrange(1, len(pai_1))
    filho_1 = pai_1[:indice] + pai_2[indice:]
    filho_2 = pai_2[:indice] + pai_1[indice:]
    return filho_1, filho_2
ag.crossover_function = crossover

def mutacao(individuo):
    indice = random.randrange(len(individuo))
    individuo[indice] += random.uniform(-1, 1)
    individuo[indice] = max(-10, min(10, individuo[indice]))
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