# Caminho Hamiltoniano

## Descrição do Projeto

Este projeto implementa um algoritmo para encontrar um **Caminho Hamiltoniano** em grafos orientados e não orientados. Um Caminho Hamiltoniano é um caminho que visita cada vértice do grafo exatamente uma vez, sendo um problema clássico em teoria dos grafos com alta complexidade computacional.

### Lógica do Algoritmo Implementado

O algoritmo utiliza a técnica de **backtracking** para explorar sistematicamente todas as possíveis sequências de vértices até encontrar um caminho válido ou determinar que não existe solução.

#### Explicação Linha a Linha

**Função `eh_seguro(v, grafo, caminho, pos)`:**

Esta função verifica se é seguro adicionar o vértice `v` na posição `pos` do caminho.

1. `if grafo[caminho[pos - 1]][v] == 0:` - Verifica se existe uma aresta entre o último vértice adicionado ao caminho e o vértice candidato `v`. Se não existir aresta (valor 0), retorna `False`.

2. `if v in caminho:` - Verifica se o vértice `v` já foi visitado no caminho atual. Se já estiver no caminho, retorna `False` para evitar repetições.

3. `return True` - Se ambas as verificações passarem, o vértice é seguro para ser adicionado.

**Função `caminho_hamiltoniano_util(grafo, caminho, pos, n)`:**

Esta função recursiva implementa o backtracking para construir o caminho hamiltoniano.

1. `if pos == n:` - Verifica se todos os vértices foram visitados (posição atual igual ao número de vértices). Se sim, retorna `True` indicando que encontrou um caminho hamiltoniano completo.

2. `for v in range(n):` - Itera sobre todos os vértices possíveis como próximo candidato.

3. `if eh_seguro(v, grafo, caminho, pos):` - Verifica se o vértice `v` pode ser adicionado com segurança.

4. `caminho[pos] = v` - Adiciona o vértice `v` na posição atual do caminho.

5. `if caminho_hamiltoniano_util(grafo, caminho, pos + 1, n):` - Chama recursivamente a função para tentar completar o caminho a partir desta escolha. Se retornar `True`, propaga o sucesso.

6. `caminho[pos] = -1` - Se a chamada recursiva falhar, remove o vértice da posição atual (backtrack) e tenta outro candidato.

7. `return False` - Se nenhum vértice funcionar, retorna `False` indicando que não há solução a partir deste ponto.

**Função `encontrar_caminho_hamiltoniano(grafo)`:**

Função principal que tenta encontrar um caminho hamiltoniano começando de cada vértice possível.

1. `n = len(grafo)` - Obtém o número de vértices do grafo.

2. `caminho = [-1] * n` - Inicializa o array do caminho com -1 (indicando posições vazias).

3. `for inicio in range(n):` - Itera sobre todos os vértices possíveis como ponto de partida.

4. `caminho[0] = inicio` - Define o vértice inicial do caminho.

5. `if caminho_hamiltoniano_util(grafo, caminho, 1, n):` - Tenta construir o restante do caminho a partir deste vértice inicial.

6. `return caminho` - Se encontrar uma solução, retorna o caminho.

7. `caminho[0] = -1` - Se falhar, reseta o vértice inicial e tenta outro.

8. `return None` - Se nenhum vértice inicial resultar em solução, retorna `None`.

**Função `main()`:**

Função de interface com o usuário.

1. Solicita ao usuário o tipo de grafo (orientado ou não orientado).

2. Solicita o número de vértices do grafo.

3. Lê a matriz de adjacência linha por linha do usuário.

4. `if tipo == 1:` - Se o grafo for não orientado, garante a simetria da matriz de adjacência copiando os valores da parte superior para a inferior.

5. Exibe a matriz de adjacência processada.

6. Chama `encontrar_caminho_hamiltoniano(grafo)` para buscar o caminho.

7. Exibe o resultado: o caminho encontrado ou mensagem indicando que não existe solução.

---

## Como Executar o Projeto

### Pré-requisitos

- Python 3.7 ou superior instalado

### Execução do Algoritmo Principal

1. Navegue até o diretório do projeto:
```bash
cd hamiltoniano
```

2. Execute o programa principal:
```bash
python main.py
```

3. Siga as instruções no terminal:
   - Escolha o tipo de grafo (1 para não orientado, 2 para orientado)
   - Informe a quantidade de vértices
   - Insira a matriz de adjacência linha por linha (valores separados por espaço)

### Exemplo de Uso

```
=== Busca de Caminho Hamiltoniano ===

Escolha o tipo de grafo:
1 - Grafo não orientado
2 - Grafo orientado
Opção: 2

Quantidade de vértices: 4

Insira a matriz de adjacência 4x4:
(Use 1 para indicar aresta e 0 para ausência de aresta)
Linha 0: 0 1 1 0
Linha 1: 0 0 1 1
Linha 2: 0 0 0 1
Linha 3: 1 0 0 0

Matriz de adjacência do grafo:
[0, 1, 1, 0]
[0, 0, 1, 1]
[0, 0, 0, 1]
[1, 0, 0, 0]

Caminho Hamiltoniano encontrado:
0 -> 1 -> 2 -> 3
```

---

## Visualização do Grafo (Ponto Extra)

### Instalação das Bibliotecas Necessárias

Para utilizar a funcionalidade de visualização, instale as bibliotecas NetworkX e Matplotlib:

```bash
pip install networkx matplotlib
```

### Execução da Visualização

1. Execute o programa de visualização:
```bash
python view.py
```

2. Siga as instruções:
   - Informe a quantidade de vértices
   - Insira a matriz de adjacência
   - Opcionalmente, informe um caminho hamiltoniano para destacá-lo no grafo

3. O programa irá:
   - Gerar uma visualização gráfica do grafo
   - Destacar o caminho hamiltoniano em vermelho (se fornecido)
   - Salvar a imagem como PNG na pasta `assets/`
   - Exibir a imagem em uma janela

### Exemplo de Grafo Visualizado

![Grafo Hamiltoniano](assets/grafo_hamiltoniano.png)

Na visualização:
- **Nós azuis** representam os vértices do grafo
- **Arestas cinzas** representam as conexões normais do grafo
- **Arestas vermelhas destacadas** representam o Caminho Hamiltoniano encontrado

---

## Relatório Técnico

### 1. Classes de Complexidade Computacional

#### 1.1. Em quais classes o Caminho Hamiltoniano se enquadra?

O problema de decisão do Caminho Hamiltoniano (determinar se existe um caminho hamiltoniano em um grafo) pertence à classe **NP-Completo**.

#### 1.2. Justificativa

**Classe P (Tempo Polinomial):**
São problemas que podem ser resolvidos em tempo polinomial. O Caminho Hamiltoniano não pertence a P (a menos que P = NP, questão ainda não resolvida), pois não se conhece nenhum algoritmo determinístico de tempo polinomial para resolvê-lo.

**Classe NP (Não-determinístico Polinomial):**
São problemas cuja solução pode ser verificada em tempo polinomial. O Caminho Hamiltoniano pertence a NP porque, dado um caminho candidato, podemos verificar em tempo O(n) se ele visita todos os vértices exatamente uma vez e se todas as arestas existem no grafo.

**Classe NP-Completo:**
São os problemas mais difíceis em NP. Um problema é NP-Completo se:
1. Pertence a NP
2. Todos os problemas em NP podem ser reduzidos a ele em tempo polinomial

O Caminho Hamiltoniano é **NP-Completo** porque satisfaz ambas as condições. Foi provado que o problema pode ser reduzido a partir do Circuito Hamiltoniano (um problema NP-Completo conhecido), e qualquer problema NP pode ser reduzido ao Caminho Hamiltoniano.

**Classe NP-Difícil (NP-Hard):**
São problemas pelo menos tão difíceis quanto os problemas NP-Completos, mas não necessariamente pertencem a NP. O problema de decisão do Caminho Hamiltoniano é NP-Completo, portanto também é **NP-Difícil**.

**Relação com o Problema do Caixeiro Viajante:**
O Problema do Caixeiro Viajante (TSP) é uma generalização do Caminho Hamiltoniano. Enquanto o Caminho Hamiltoniano busca apenas um caminho que visite todos os vértices uma vez, o TSP busca o caminho de menor custo que visite todos os vértices e retorne ao ponto inicial. O TSP é NP-Difícil na sua versão de otimização, e sua versão de decisão é NP-Completa. A existência de um Caminho Hamiltoniano é uma condição necessária para a existência de uma solução do TSP, demonstrando a estreita relação entre os problemas.

---

### 2. Análise da Complexidade Assintótica de Tempo

#### 2.1. Complexidade Temporal do Algoritmo

A complexidade temporal do algoritmo de backtracking implementado é **O(n!)** no pior caso, onde n é o número de vértices do grafo.

#### 2.2. Como essa complexidade foi determinada

**Método utilizado: Contagem de Operações e Análise de Recorrência**

**Análise detalhada:**

1. **Função `eh_seguro()`:**
   - Verifica se existe aresta: O(1)
   - Verifica se vértice está no caminho: O(n) no pior caso
   - Complexidade: O(n)

2. **Função `caminho_hamiltoniano_util()`:**
   
   Esta função recursiva explora a árvore de possibilidades:
   
   - No primeiro nível (pos = 1), testa até n vértices
   - No segundo nível (pos = 2), para cada escolha anterior, testa até (n-1) vértices
   - No terceiro nível (pos = 3), para cada caminho anterior, testa até (n-2) vértices
   - E assim sucessivamente...

   A relação de recorrência é:
   ```
   T(n) = n × T(n-1) + O(n)
   ```
   
   Expandindo esta recorrência:
   ```
   T(n) = n × [(n-1) × T(n-2) + O(n-1)] + O(n)
        = n × (n-1) × T(n-2) + O(n²)
        = n × (n-1) × (n-2) × T(n-3) + O(n³)
        ...
        = n! + O(n! × n)
   ```

3. **Função `encontrar_caminho_hamiltoniano()`:**
   
   Esta função tenta cada vértice como ponto de partida:
   - Loop externo: n iterações
   - Cada iteração chama `caminho_hamiltoniano_util()`: O(n!)
   - Complexidade total: O(n × n!) = O((n+1)!)
   
   Podemos simplificar para **O(n!)** pois os termos de ordem inferior tornam-se insignificantes para valores grandes de n.

**Conclusão:**
A complexidade exponencial O(n!) reflete a natureza do backtracking, que no pior caso precisa explorar todas as permutações possíveis dos vértices para encontrar um caminho hamiltoniano ou determinar que não existe.

---

### 3. Aplicação do Teorema Mestre

#### 3.1. É possível aplicar o Teorema Mestre?

**Não**, não é possível aplicar o Teorema Mestre ao algoritmo de Caminho Hamiltoniano implementado.

#### 3.2. Justificativa

O **Teorema Mestre** é uma ferramenta para resolver relações de recorrência da forma:

```
T(n) = a × T(n/b) + f(n)
```

onde:
- `a ≥ 1` é o número de subproblemas
- `b > 1` é o fator de redução do tamanho do problema
- `f(n)` é o custo de dividir e combinar os subproblemas

**Critérios de aplicabilidade do Teorema Mestre:**

1. A recorrência deve ter a forma específica acima
2. O problema deve ser dividido em subproblemas de tamanho igual (n/b)
3. O número de subproblemas deve ser constante (a)

**Por que não se aplica ao nosso algoritmo:**

A relação de recorrência do nosso algoritmo é:

```
T(n) = n × T(n-1) + O(n)
```

Esta recorrência não se encaixa no formato do Teorema Mestre porque:

1. **Redução não divisória:** O tamanho do problema diminui por subtração (n-1) em vez de divisão (n/b). O Teorema Mestre requer divisão do problema.

2. **Número variável de subproblemas:** O número de subproblemas (n) não é constante, mas depende do tamanho atual do problema. O Teorema Mestre requer que `a` seja constante.

3. **Estrutura de ramificação diferente:** O algoritmo cria n ramificações no primeiro nível, (n-1) no segundo, (n-2) no terceiro, etc., formando uma árvore de decisão fatorial, não uma árvore de divisão e conquista.

**Alternativas para análise:**

Para algoritmos de backtracking como este, as técnicas apropriadas são:
- Análise de árvore de recursão
- Contagem de operações nos piores casos
- Expansão direta da recorrência
- Análise combinatória do espaço de busca

---

### 4. Análise dos Casos de Complexidade

#### 4.1. Diferenças entre os Casos de Complexidade

**Melhor Caso: O(n²)**

O melhor caso ocorre quando o primeiro vértice escolhido como ponto de partida leva imediatamente a um caminho hamiltoniano válido nas primeiras tentativas.

**Cenário:**
- O grafo tem uma estrutura sequencial (caminho linear) onde os vértices estão conectados em ordem: 0→1→2→...→(n-1)
- O algoritmo começa pelo vértice 0
- Cada escolha de próximo vértice é bem-sucedida na primeira tentativa

**Análise:**
- Loop externo (tentando vértices iniciais): apenas 1 iteração bem-sucedida
- Para cada posição no caminho: verifica O(1) vértices candidatos
- Verificação de segurança: O(n) por vértice
- Total: O(n) posições × O(n) verificações = O(n²)

**Caso Médio: O(n! / 2)**

Na prática, o caso médio depende fortemente da estrutura do grafo e da densidade de arestas.

**Análise estatística:**
- Para grafos aleatórios, nem todos os n! caminhos precisam ser explorados
- O algoritmo pode descartar ramos inteiros da árvore de busca quando detecta impossibilidade
- A poda (backtracking) reduz significativamente o espaço de busca
- Empiricamente, observa-se complexidade proporcional a uma fração de n!

**Fatores que influenciam o caso médio:**
- Densidade de arestas: grafos mais densos tendem a ter mais caminhos válidos, reduzindo a busca
- Estrutura do grafo: grafos com gargalos permitem poda mais agressiva
- Ordem de tentativa dos vértices: pode afetar significativamente o número de backtrackings

**Pior Caso: O(n!)**

O pior caso ocorre quando o algoritmo precisa explorar praticamente todas as permutações possíveis dos vértices antes de encontrar uma solução ou concluir que não existe.

**Cenários que levam ao pior caso:**
- Grafo sem caminho hamiltoniano: o algoritmo explora todas as possibilidades antes de concluir impossibilidade
- Grafo completo ou quase completo: muitos caminhos parecem promissores inicialmente, mas falham em posições avançadas
- Caminho hamiltoniano existe apenas começando pelo último vértice testado

**Análise:**
- Loop externo: testa todos os n vértices como início
- Para cada início: explora árvore de decisão com n! folhas possíveis
- Total de operações proporcional a n! no pior cenário

#### 4.2. Impacto no Desempenho do Algoritmo

**1. Escalabilidade:**

| n | Melhor Caso | Pior Caso |
|---|-------------|-----------|
| 5 | 25 | 120 |
| 10 | 100 | 3.628.800 |
| 15 | 225 | ~1,3 trilhão |
| 20 | 400 | ~2,4 × 10¹⁸ |

A diferença exponencial entre melhor e pior caso torna o algoritmo prático apenas para grafos pequenos (n < 20) no pior caso.

**2. Estratégias de mitigação:**

- **Ordenação heurística:** Tentar primeiro vértices com menor grau pode reduzir backtracking
- **Poda inteligente:** Detectar situações impossíveis mais cedo na recursão
- **Programação dinâmica:** Algoritmo de Held-Karp reduz para O(n² × 2ⁿ), melhor que O(n!) para n > 10
- **Algoritmos aproximados:** Para grafos grandes, aceitar soluções aproximadas com garantias de qualidade

**3. Aplicabilidade prática:**

- **Grafos pequenos (n ≤ 15):** Algoritmo de backtracking é aceitável
- **Grafos médios (15 < n ≤ 25):** Considerar programação dinâmica
- **Grafos grandes (n > 25):** Necessário usar heurísticas ou algoritmos aproximados

**4. Influência da estrutura do grafo:**

- **Grafos esparsos:** Melhor desempenho devido à poda eficiente
- **Grafos densos:** Desempenho próximo ao pior caso devido a muitas escolhas válidas
- **Grafos com estrutura especial:** DAGs, grafos bipartidos e outras estruturas podem permitir algoritmos polinomiais específicos

**Conclusão:**

A variação entre O(n²) e O(n!) demonstra que o desempenho do algoritmo de backtracking é extremamente sensível à estrutura do grafo de entrada. Para aplicações práticas, é crucial considerar características do problema específico e escolher a abordagem algorítmica apropriada, possivelmente combinando backtracking com heurísticas ou usando algoritmos alternativos para instâncias maiores.

---

## Estrutura do Projeto

```
hamiltoniano/
│
├── main.py                 # Implementação do algoritmo de Caminho Hamiltoniano
├── view.py                 # Visualização do grafo (ponto extra)
├── README.md               # Documentação completa do projeto
├── atividade.md            # Enunciado do projeto
│
└── assets/                 # Pasta para imagens geradas
    └── grafo_hamiltoniano.png
```

---

## Tecnologias Utilizadas

- **Python 3.7+**
- **NetworkX** (para visualização de grafos)
- **Matplotlib** (para renderização gráfica)

---

## Referências

- Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2009). *Introduction to Algorithms* (3rd ed.). MIT Press.
- Karp, R. M. (1972). *Reducibility among Combinatorial Problems*. In Complexity of Computer Computations (pp. 85-103).
- Material da disciplina: AULA 02_Introdução à teoria da complexidade.pdf

---

## Autor
Lucas Cerqueira Azevedo

Projeto desenvolvido como atividade da disciplina de Fundamentos de Projeto e Análise de Algoritmos (FPAA) - PUC.
