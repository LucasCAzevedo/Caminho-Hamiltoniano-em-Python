import networkx as nx
import matplotlib.pyplot as plt


def visualizar_grafo_com_caminho(grafo, caminho=None):
    n = len(grafo)
    G = nx.DiGraph()
    
    for i in range(n):
        G.add_node(i)
    
    for i in range(n):
        for j in range(n):
            if grafo[i][j] == 1:
                G.add_edge(i, j)
    
    pos = nx.spring_layout(G, seed=42)
    
    plt.figure(figsize=(12, 8))
    
    nx.draw_networkx_nodes(G, pos, node_color='lightblue', 
                          node_size=800, alpha=0.9)
    
    nx.draw_networkx_labels(G, pos, font_size=16, 
                           font_weight='bold')
    
    if caminho:
        arestas_normais = [(i, j) for i in range(n) for j in range(n) 
                          if grafo[i][j] == 1]
        arestas_caminho = [(caminho[i], caminho[i+1]) 
                          for i in range(len(caminho)-1)]
        
        arestas_somente_normais = [e for e in arestas_normais 
                                   if e not in arestas_caminho]
        
        nx.draw_networkx_edges(G, pos, arestas_somente_normais, 
                              edge_color='gray', arrows=True, 
                              arrowsize=20, width=1.5, alpha=0.5)
        
        nx.draw_networkx_edges(G, pos, arestas_caminho, 
                              edge_color='red', arrows=True, 
                              arrowsize=25, width=3.5, alpha=0.9)
    else:
        nx.draw_networkx_edges(G, pos, edge_color='gray', 
                              arrows=True, arrowsize=20, 
                              width=1.5, alpha=0.5)
    
    plt.title("Visualização do Grafo com Caminho Hamiltoniano", 
             fontsize=18, fontweight='bold')
    plt.axis('off')
    plt.tight_layout()
    
    plt.savefig('assets/grafo_hamiltoniano.png', dpi=300, 
               bbox_inches='tight')
    print("\nImagem salva em: assets/grafo_hamiltoniano.png")
    
    plt.show()


def main():
    print("=== Visualização de Grafo com Caminho Hamiltoniano ===\n")
    
    n = int(input("Quantidade de vértices: "))
    
    grafo = [[0] * n for _ in range(n)]
    
    print(f"\nInsira a matriz de adjacência {n}x{n}:")
    print("(Use 1 para indicar aresta e 0 para ausência de aresta)")
    
    for i in range(n):
        linha = input(f"Linha {i}: ").split()
        for j in range(n):
            grafo[i][j] = int(linha[j])
    
    print("\nDeseja informar um caminho hamiltoniano? (s/n): ", end='')
    resposta = input().lower()
    
    caminho = None
    if resposta == 's':
        print("Digite o caminho (vértices separados por espaço): ", end='')
        caminho = list(map(int, input().split()))
    
    visualizar_grafo_com_caminho(grafo, caminho)


if __name__ == "__main__":
    main()
