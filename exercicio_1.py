import time
import matplotlib.pyplot as plt

numeros = []
with open("numeros_aleatorios.txt", "r") as arquivo:
    for linha in arquivo:
        numero = int(linha.strip())
        numeros.append(numero)

def selection_sort(lista):
    tempo_inicio = time.time()
    for i in range(len(lista) - 1):
        menor_index = i
        for j in range(i + 1, len(lista)):
            if lista[menor_index] > lista[j]:
                menor_index = j
        if menor_index != i:
            lista[i], lista[menor_index] = lista[menor_index], lista[i]
    tempo_final = time.time()
    return {"lista":lista, "tempo_execucao":tempo_final - tempo_inicio}

def insertion_sort(lista):
    tempo_inicio = time.time()
    for i in range(1, len(lista)):
        deslocamento = 0
        valor_inicial = lista[i]
        for j in range(i - 1, -1, -1):
            if valor_inicial < lista[j]:
                deslocamento += 1
                lista[j + 1] = lista[j]
            else:
                break
        lista[i - deslocamento] = valor_inicial
    tempo_final = time.time()
    return {"lista":lista, "tempo_execucao":tempo_final - tempo_inicio}

def bubble_sort(lista):
    tempo_inicio = time.time()
    alteracoes = True
    while alteracoes:
        alteracoes = False
        for i in range(len(lista) - 1):
            if lista[i] > lista[i + 1]:
                alteracoes = True
                lista[i], lista[i + 1] = lista[i + 1], lista[i]
    tempo_final = time.time()
    return {"lista":lista, "tempo_execucao":tempo_final - tempo_inicio}

def merge_sort(lista):
    if len(lista) <= 1:
        return lista
    pivo = len(lista) // 2
    sub_lista_1 = merge_sort(lista[:pivo])
    sub_lista_2 = merge_sort(lista[pivo:])

    return merge(sub_lista_1, sub_lista_2)

def merge(lista_1, lista_2):
    
    lista_final = []
    i = 0
    j = 0
    while i < len(lista_1) and j < len(lista_2):
        if lista_1[i] < lista_2[j]:
            lista_final.append(lista_1[i])
            i += 1
        else:
            lista_final.append(lista_2[j])
            j += 1 
    lista_final.extend(lista_1[i:])
    lista_final.extend(lista_2[j:])

    return lista_final

def quick_sort(lista):
    if len(lista) <= 1:
        return lista
    pivo = len(lista) // 2
    lista_maiores = [item for item in lista if item > lista[pivo]]
    lista_menores = [item for item in lista if item < lista[pivo]]
    lista_iguais = [item for item in lista if item == lista[pivo]]

    return quick_sort(lista_menores) + lista_iguais + quick_sort(lista_maiores)

def calculador_tempo_execucao(funcao_sort, lista):
    inicio_tempo = time.time()
    lista_ordenada = funcao_sort(lista)
    final_tempo = time.time()
    return {"lista":lista_ordenada, "tempo_execucao": final_tempo - inicio_tempo }


print("----- SELECTION SORT -----")
lista_testes_selection_sort = [selection_sort(numeros[:100]), selection_sort(numeros[:500]), selection_sort(numeros[:1000]), selection_sort(numeros[:5000]), selection_sort(numeros[:10000]), selection_sort(numeros[:50000]), selection_sort(numeros[:100000])]
print(lista_testes_selection_sort[0]["tempo_execucao"])
print(lista_testes_selection_sort[1]["tempo_execucao"])
print(lista_testes_selection_sort[2]["tempo_execucao"])
print(lista_testes_selection_sort[3]["tempo_execucao"])
print(lista_testes_selection_sort[4]["tempo_execucao"])
print(lista_testes_selection_sort[5]["tempo_execucao"])
print(lista_testes_selection_sort[6]["tempo_execucao"])
print("--------------------------")

print("----- INSERTION SORT -----")
lista_testes_insertion_sort = [insertion_sort(numeros[:100]), insertion_sort(numeros[:500]), insertion_sort(numeros[:1000]), insertion_sort(numeros[:5000]), insertion_sort(numeros[:10000]), insertion_sort(numeros[:50000]), insertion_sort(numeros[:100000])]
print(lista_testes_insertion_sort[0]["tempo_execucao"])
print(lista_testes_insertion_sort[1]["tempo_execucao"])
print(lista_testes_insertion_sort[2]["tempo_execucao"])
print(lista_testes_insertion_sort[3]["tempo_execucao"])
print(lista_testes_insertion_sort[4]["tempo_execucao"])
print(lista_testes_insertion_sort[5]["tempo_execucao"])
print(lista_testes_insertion_sort[6]["tempo_execucao"])
print("--------------------------")

print("----- BUBBLE SORT -----")
lista_testes_bubble_sort = [bubble_sort(numeros[:100]), bubble_sort(numeros[:500]), bubble_sort(numeros[:1000]), bubble_sort(numeros[:5000]), bubble_sort(numeros[:10000]), bubble_sort(numeros[:50000]), bubble_sort(numeros[:100000])]
print(lista_testes_bubble_sort[0]["tempo_execucao"])
print(lista_testes_bubble_sort[1]["tempo_execucao"])
print(lista_testes_bubble_sort[2]["tempo_execucao"])
print(lista_testes_bubble_sort[3]["tempo_execucao"])
print(lista_testes_bubble_sort[4]["tempo_execucao"])
print(lista_testes_bubble_sort[5]["tempo_execucao"])
print(lista_testes_bubble_sort[6]["tempo_execucao"])
print("--------------------------")

print("----- MERGE SORT -----")
lista_testes_merge_sort = [calculador_tempo_execucao(merge_sort, numeros[:100]), calculador_tempo_execucao(merge_sort, numeros[:500]), calculador_tempo_execucao(merge_sort, numeros[:1000]), calculador_tempo_execucao(merge_sort, numeros[:5000]), calculador_tempo_execucao(merge_sort, numeros[:10000]),calculador_tempo_execucao(merge_sort, numeros[:50000]), calculador_tempo_execucao(merge_sort, numeros[:100000])]
print(lista_testes_merge_sort[0]["tempo_execucao"])
print(lista_testes_merge_sort[1]["tempo_execucao"])
print(lista_testes_merge_sort[2]["tempo_execucao"])
print(lista_testes_merge_sort[3]["tempo_execucao"])
print(lista_testes_merge_sort[4]["tempo_execucao"])
print(lista_testes_merge_sort[5]["tempo_execucao"])
print(lista_testes_merge_sort[6]["tempo_execucao"])
print("--------------------------")

print("----- QUICK SORT -----")
lista_testes_quick_sort = [calculador_tempo_execucao(quick_sort, numeros[:100]), calculador_tempo_execucao(quick_sort, numeros[:500]), calculador_tempo_execucao(quick_sort, numeros[:1000]), calculador_tempo_execucao(quick_sort, numeros[:5000]), calculador_tempo_execucao(quick_sort, numeros[:10000]),calculador_tempo_execucao(quick_sort, numeros[:50000]), calculador_tempo_execucao(quick_sort, numeros[:100000])]
print(lista_testes_quick_sort[0]["tempo_execucao"])
print(lista_testes_quick_sort[1]["tempo_execucao"])
print(lista_testes_quick_sort[2]["tempo_execucao"])
print(lista_testes_quick_sort[3]["tempo_execucao"])
print(lista_testes_quick_sort[4]["tempo_execucao"])
print(lista_testes_quick_sort[5]["tempo_execucao"])
print(lista_testes_quick_sort[6]["tempo_execucao"])
print("--------------------------")

lista_testes_len_listas_selection_sort = [len(item["lista"]) for item in lista_testes_selection_sort]
lista_testes_tempo_selection_sort = [item["tempo_execucao"] for item in lista_testes_selection_sort]
plt.figure(figsize=(8, 5))
plt.plot(lista_testes_len_listas_selection_sort, lista_testes_tempo_selection_sort, marker='o', linestyle='-', color='#4CAF50', label='Selection Sort')
plt.xlabel('Tamanho da Lista (n)')
plt.ylabel('Tempo de Execução (segundos)')
plt.title('Desempenho do Selection Sort')
plt.grid(True)
plt.legend()
plt.show()

lista_testes_len_listas_insertion_sort = [len(item["lista"]) for item in lista_testes_insertion_sort]
lista_testes_tempo_insertion_sort = [item["tempo_execucao"] for item in lista_testes_insertion_sort]
plt.figure(figsize=(8, 5))
plt.plot(lista_testes_len_listas_insertion_sort, lista_testes_tempo_insertion_sort, marker='o', linestyle='-', color='#4CAF50', label='Insertion Sort')
plt.xlabel('Tamanho da Lista (n)')
plt.ylabel('Tempo de Execução (segundos)')
plt.title('Desempenho do Insertion Sort')
plt.grid(True)
plt.legend()
plt.show()

lista_testes_len_listas_bubble_sort = [len(item["lista"]) for item in lista_testes_bubble_sort]
lista_testes_tempo_bubble_sort = [item["tempo_execucao"] for item in lista_testes_bubble_sort]
plt.figure(figsize=(8, 5))
plt.plot(lista_testes_len_listas_bubble_sort, lista_testes_tempo_bubble_sort, marker='o', linestyle='-', color='#4CAF50', label='Bubble Sort')
plt.xlabel('Tamanho da Lista (n)')
plt.ylabel('Tempo de Execução (segundos)')
plt.title('Desempenho do Bubble Sort')
plt.grid(True)
plt.legend()
plt.show()

lista_testes_len_listas_merge_sort = [len(item["lista"]) for item in lista_testes_merge_sort]
lista_testes_tempo_merge_sort = [item["tempo_execucao"] for item in lista_testes_merge_sort]
plt.figure(figsize=(8, 5))
plt.plot(lista_testes_len_listas_merge_sort, lista_testes_tempo_merge_sort, marker='o', linestyle='-', color='#4CAF50', label='Merge Sort')
plt.xlabel('Tamanho da Lista (n)')
plt.ylabel('Tempo de Execução (segundos)')
plt.title('Desempenho do Merge Sort')
plt.grid(True)
plt.legend()
plt.show()

lista_testes_len_listas_quick_sort = [len(item["lista"]) for item in lista_testes_quick_sort]
lista_testes_tempo_quick_sort = [item["tempo_execucao"] for item in lista_testes_quick_sort]
plt.figure(figsize=(8, 5))
plt.plot(lista_testes_len_listas_quick_sort, lista_testes_tempo_quick_sort, marker='o', linestyle='-', color='#4CAF50', label='Quick Sort')
plt.xlabel('Tamanho da Lista (n)')
plt.ylabel('Tempo de Execução (segundos)')
plt.title('Desempenho do Quick Sort')
plt.grid(True)
plt.legend()
plt.show()