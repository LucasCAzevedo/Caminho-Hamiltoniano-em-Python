from view import visualizar_grafo_com_caminho

grafo = [
    [0, 1, 1, 0],
    [0, 0, 1, 1],
    [0, 0, 0, 1],
    [1, 0, 0, 0]
]

caminho = [0, 1, 2, 3]

print("Gerando visualização do grafo...")
print(f"Caminho Hamiltoniano: {' -> '.join(map(str, caminho))}")
visualizar_grafo_com_caminho(grafo, caminho)
print("\nVisualização concluída!")
