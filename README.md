# CCI620: Inteligência Artificial (laboratório)

Exercícios do laboratório da disciplina de Inteligência Artificial da FEI: algoritmo genético (GA) e otimização por enxame de partículas (PSO) aplicados a dois problemas de otimização.

| Arquivo | Problema | Técnica | Bibliotecas |
|---|---|---|---|
| `Knapsack_problem_GA.py` | Mochila | Algoritmo genético com crossover, mutação e seleção por roleta | pyeasyga |
| `Knapsack_problem_PSO.py` | Mochila | PSO | pyswarms, NumPy |
| `RaizesDaFunção_problem_GA.py` | Raízes de uma função | Algoritmo genético | pyeasyga |
| `RaizesDaFunção_problem_PSO.py` | Raízes de uma função | PSO | pyswarms, NumPy |

## Como rodar

```bash
pip install pyeasyga pyswarms numpy
python Knapsack_problem_GA.py
```

Cada script roda sozinho e imprime a melhor solução encontrada.
