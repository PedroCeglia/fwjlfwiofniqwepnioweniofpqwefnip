def lcs(sub_sequencia_1, sub_sequencia_2):
    comprimento_sub_sequencia_1, comprimento_sub_sequencia_2 = len(sub_sequencia_1), len(sub_sequencia_2)
    matriz_de_comprimentos = [[0] * (comprimento_sub_sequencia_2 + 1) for _ in range(comprimento_sub_sequencia_1 + 1)]
    
    for i in range(1, comprimento_sub_sequencia_1 + 1):
        for j in range(1, comprimento_sub_sequencia_2 + 1):
            if sub_sequencia_1[i-1] == sub_sequencia_2[j-1]:
                matriz_de_comprimentos[i][j] = matriz_de_comprimentos[i-1][j-1] + 1
            else:
                matriz_de_comprimentos[i][j] = max(matriz_de_comprimentos[i-1][j], matriz_de_comprimentos[i][j-1])
    
    return matriz_de_comprimentos[comprimento_sub_sequencia_1][comprimento_sub_sequencia_2]


sub_sequencia_1, sub_sequencia_2 = "ABCBDAB", "BDCAB"
print(f"Comprimento da LCS: {lcs(sub_sequencia_1, sub_sequencia_2)}")  