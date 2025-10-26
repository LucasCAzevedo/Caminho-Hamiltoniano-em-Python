def eh_seguro(v, grafo, caminho, pos):
    if grafo[caminho[pos - 1]][v] == 0:
        return False
    
    if v in caminho:
        return False
    
    return True


def caminho_hamiltoniano_util(grafo, caminho, pos, n):
    if pos == n:
        return True
    
    for v in range(n):
        if eh_seguro(v, grafo, caminho, pos):
            caminho[pos] = v
            
            if caminho_hamiltoniano_util(grafo, caminho, pos + 1, n):
                return True
            
            caminho[pos] = -1
    
    return False


def encontrar_caminho_hamiltoniano(grafo):
    n = len(grafo)
    caminho = [-1] * n
    
    for inicio in range(n):
        caminho[0] = inicio
        
        if caminho_hamiltoniano_util(grafo, caminho, 1, n):
            return caminho
        
        caminho[0] = -1
    
    return None


def main():
    print("=== Busca de Caminho Hamiltoniano ===\n")
    
    print("Escolha o tipo de grafo:")
    print("1 - Grafo não orientado")
    print("2 - Grafo orientado")
    tipo = int(input("Opção: "))
    
    n = int(input("\nQuantidade de vértices: "))
    
    grafo = [[0] * n for _ in range(n)]
    
    print(f"\nInsira a matriz de adjacência {n}x{n}:")
    print("(Use 1 para indicar aresta e 0 para ausência de aresta)")
    
    for i in range(n):
        linha = input(f"Linha {i}: ").split()
        for j in range(n):
            grafo[i][j] = int(linha[j])
    
    if tipo == 1:
        for i in range(n):
            for j in range(i + 1, n):
                if grafo[i][j] != grafo[j][i]:
                    grafo[j][i] = grafo[i][j]
    
    print("\nMatriz de adjacência do grafo:")
    for linha in grafo:
        print(linha)
    
    caminho = encontrar_caminho_hamiltoniano(grafo)
    
    if caminho:
        print("\nCaminho Hamiltoniano encontrado:")
        print(" -> ".join(map(str, caminho)))
    else:
        print("\nNão existe Caminho Hamiltoniano neste grafo.")


if __name__ == "__main__":
    main()
