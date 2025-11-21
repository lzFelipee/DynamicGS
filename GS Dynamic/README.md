# Global Solution – Dynamic Programming (FIAP 2025/1)
**Curso:** Engenharia de Software – 2ESA 
**Disciplina:** Dynamic Programming  
**Professor:** Marcelo Amorim  
**Integrantes:**  
- LUIZ FELIPE MOTTA DA SILVA (RM 559126)       
- DAYANA TICONA QUISPE (RM 558023)   

---

## 🎯 Objetivo do Projeto
O trabalho consiste em resolver o problema de **otimização de portfólio**, onde uma empresa precisa escolher os projetos que maximizam o valor entregue sem ultrapassar o limite de horas-especialista.
Esse problema é equivalente ao clássico **Knapsack 0/1**.

---

## 📌 O que foi implementado

O arquivo **`main.py`** contém as quatro abordagens obrigatórias:

### ✅ 1. Estratégia Gulosa (Greedy)
- Ordena os projetos pela razão **Valor / Horas**
- Escolhe enquanto couber
- **Não garante a solução ótima**

### ✅ 2. Recursiva Pura
- Testa todas as combinações possíveis
- Muito lenta (O(2ⁿ)), mas didática

### ✅ 3. Top-Down com Memoização
- Mesma lógica da recursão, porém armazenando resultados
- Evita chamadas repetidas
- Complexidade: **O(n * C)**

### ✅ 4. Bottom-Up (Programação Dinâmica Iterativa)
- Cria uma tabela DP
- Encontra sempre a solução ótima
- Complexidade: **O(n * C)**

---

## 🧪 Como executar
1. Tenha Python 3 instalado  
2. Execute:

```bash
python main.py