"""
Trabalho Global Solution - Dynamic Programming
FIAP 2025/2

Tema: Otimização de Portfólio de Projetos (Problema da Mochila)

Este arquivo contém as quatro abordagens:
1. Estratégia Gulosa (Greedy)
2. Recursão Pura (sem otimização)
3. Programação Dinâmica Top-Down (Memoização)
4. Programação Dinâmica Bottom-Up (Iterativa)
"""

from typing import List, Tuple


# Cada projeto é representado como (nome, valor, horas)
Project = Tuple[str, int, int]


#  FASE 1 — Estratégia Gulosa (Greedy)

def greedy_knapsack(projects: List[Project], capacity: int):
    """
    Estratégia gulosa baseada na razão Valor/Horas.
    Essa estratégia NÃO garante solução ótima no Knapsack 0/1,
    mas é fácil de implementar e ajuda a visualizar o problema.

    Complexidade: O(n log n) por causa da ordenação.
    """
    # Criamos uma lista com índice e razão V/E
    ranked = []
    for i, p in enumerate(projects):
        ratio = p[1] / p[2]
        ranked.append((i, p[0], p[1], p[2], ratio))

    # Ordena pela razão (maior primeiro)
    ranked.sort(key=lambda x: x[4], reverse=True)

    total_value = 0
    remaining = capacity
    chosen = []

    # Seleção gulosa
    for idx, name, value, hours, ratio in ranked:
        if hours <= remaining:
            chosen.append(idx)
            total_value += value
            remaining -= hours

    chosen.sort()
    return total_value, chosen


#  FASE 2 — Recursão Pura (sem memoização)

def recursive_knapsack(projects: List[Project], capacity: int):
    """
    Solução recursiva que tenta TODAS as combinações possíveis.
    Muito lenta, mas didática.

    Complexidade: O(2^n)
    """
    n = len(projects)

    def rec(i, c):
        # Se acabaram os projetos ou não resta capacidade
        if i < 0 or c <= 0:
            return 0

        name, value, hours = projects[i]

        # Se não cabe, só podemos pular o projeto
        if hours > c:
            return rec(i - 1, c)

        # Testa incluir e não incluir
        include = value + rec(i - 1, c - hours)
        exclude = rec(i - 1, c)
        return max(include, exclude)

    max_value = rec(n - 1, capacity)

    # Reconstrução da escolha
    chosen = []
    i, c = n - 1, capacity

    while i >= 0 and c > 0:
        name, value, hours = projects[i]

        if hours > c:
            i -= 1
            continue

        without = rec(i - 1, c)
        with_item = value + rec(i - 1, c - hours)

        if with_item > without:
            chosen.append(i)
            c -= hours

        i -= 1

    chosen.sort()
    return max_value, chosen

#  FASE 3 — DP Top-Down (Memoização)

def memoized_knapsack(projects: List[Project], capacity: int):
    """
    Recursão + memoização.
    Armazena resultados já calculados e evita repetir subproblemas.

    Complexidade: O(n * C)
    """
    n = len(projects)
    memo = {}

    def rec(i, c):
        if i < 0 or c <= 0:
            return 0

        if (i, c) in memo:
            return memo[(i, c)]

        name, value, hours = projects[i]

        if hours > c:
            memo[(i, c)] = rec(i - 1, c)
            return memo[(i, c)]

        include = value + rec(i - 1, c - hours)
        exclude = rec(i - 1, c)

        memo[(i, c)] = max(include, exclude)
        return memo[(i, c)]

    max_value = rec(n - 1, capacity)

    # Reconstrução
    chosen = []
    i, c = n - 1, capacity

    while i >= 0 and c > 0:
        name, value, hours = projects[i]

        if hours > c:
            i -= 1
            continue

        without = rec(i - 1, c)
        with_item = value + rec(i - 1, c - hours)

        if with_item > without:
            chosen.append(i)
            c -= hours

        i -= 1

    chosen.sort()
    return max_value, chosen


#  FASE 4 — DP Bottom-Up (Iterativo)

def dp_bottom_up_knapsack(projects: List[Project], capacity: int):
    """
    Programação dinâmica iterativa.

    Tabela T[i][c] = melhor valor usando os i primeiros itens
                     com capacidade c.

    Complexidade: O(n * C)
    """
    n = len(projects)

    # Criamos a tabela (n+1) x (capacity+1)
    T = [[0] * (capacity + 1) for _ in range(n + 1)]

    # Preenche a tabela
    for i in range(1, n + 1):
        name, value, hours = projects[i - 1]

        for c in range(capacity + 1):

            if hours > c:
                # Não cabe
                T[i][c] = T[i - 1][c]
            else:
                # Testa incluir ou não
                T[i][c] = max(
                    T[i - 1][c],
                    value + T[i - 1][c - hours]
                )

    max_value = T[n][capacity]

    # Reconstrução dos itens escolhidos
    chosen = []
    c = capacity
    i = n

    while i > 0 and c >= 0:
        if T[i][c] != T[i - 1][c]:
            chosen.append(i - 1)
            c -= projects[i - 1][2]
        i -= 1

    chosen.sort()
    return max_value, chosen



#  Função para testes (usada ao rodar o arquivo)

def print_solution(projects, cap, func):
    value, chosen = func(projects, cap)
    chosen_names = [projects[i][0] for i in chosen]
    print(f"{func.__name__}: valor={value}, projetos={chosen_names}")


def run_tests():
    print("\n=== TESTE PRINCIPAL (enunciado) ===\n")
    projects = [
        ("Projeto A", 12, 4),
        ("Projeto B", 10, 3),
        ("Projeto C", 7, 2),
        ("Projeto D", 4, 3),
    ]

    for f in [greedy_knapsack, recursive_knapsack, memoized_knapsack, dp_bottom_up_knapsack]:
        print_solution(projects, 10, f)

    print("\n=== CASO ONDE A GULOSA FALHA ===\n")
    hard = [
        ("I1", 60, 10),
        ("I2", 100, 20),
        ("I3", 120, 30),
    ]

    for f in [greedy_knapsack, recursive_knapsack, memoized_knapsack, dp_bottom_up_knapsack]:
        print_solution(hard, 50, f)


if __name__ == "__main__":
    run_tests()
