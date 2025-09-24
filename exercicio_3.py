import random
from collections import deque

elementos = []
with open("numeros_aleatorios_2.txt", "r") as arquivo:
    for linha in arquivo:
        elemento = int(linha.strip())
        elementos.append(elemento)
    

def criar_no(valor):
    return {'valor': valor, 'esquerda': None, 'direita': None}


def inserir(raiz, valor):
    if raiz is None:
        return criar_no(valor)
    if valor < raiz['valor']:
        raiz['esquerda'] = inserir(raiz['esquerda'], valor)
    elif valor > raiz['valor']:
        raiz['direita'] = inserir(raiz['direita'], valor)
    return raiz

def get_altura(raiz):
    if raiz is None:
        return 0
    return 1 + max(get_altura(raiz['esquerda']), get_altura(raiz['direita']))

def pre_ordem(raiz):
    if raiz:
        print(raiz['valor'], end=' ')
        pre_ordem(raiz['esquerda'])
        pre_ordem(raiz['direita'])

def pos_ordem(raiz):
    if raiz:
        pos_ordem(raiz['esquerda'])
        pos_ordem(raiz['direita'])
        print(raiz['valor'], end=' ')

def in_ordem(raiz):
    if raiz:
        in_ordem(raiz['esquerda'])
        print(raiz['valor'], end=' ')
        in_ordem(raiz['direita'])

def em_nivel(raiz):
    if not raiz:
        return
    fila = deque([raiz])
    while fila:
        node = fila.popleft()
        print(node['valor'], end=' ')
        if node['esquerda']:
            fila.append(node['esquerda'])
        if node['direita']:
            fila.append(node['direita'])

def min_valor_node(node):
    current = node
    while current['esquerda'] is not None:
        current = current['esquerda']
    return current

def deletar(raiz, valor):
    if raiz is None:
        return raiz
    if valor < raiz['valor']:
        raiz['esquerda'] = deletar(raiz['esquerda'], valor)
    elif valor > raiz['valor']:
        raiz['direita'] = deletar(raiz['direita'], valor)
    else:
        if raiz['esquerda'] is None:
            return raiz['direita']
        elif raiz['direita'] is None:
            return raiz['esquerda']
        temp = min_valor_node(raiz['direita'])
        raiz['valor'] = temp['valor']
        raiz['direita'] = deletar(raiz['direita'], temp['valor'])
    return raiz

raiz = None
for elem in elementos:
    raiz = inserir(raiz, elem)


get_altura_arvore = get_altura(raiz)
print(f"get_Altura da árvore: {get_altura_arvore}")


print("\nPercurso Pré-ordem:")
pre_ordem(raiz)
print("\nPercurso Pós-ordem:")
pos_ordem(raiz)
print("\nPercurso In-ordem:")
in_ordem(raiz)
print("\nPercurso Em nível:")
em_nivel(raiz)


valor_raiz = raiz['valor']
print(f"\n\nDeletando a raiz (valor: {valor_raiz})")
raiz = deletar(raiz, valor_raiz)
print("Árvore após deletar a raiz (percurso em nível):")
em_nivel(raiz)

if raiz and raiz['esquerda']:
    valor_esquerda = raiz['esquerda']['valor']
    print(f"\n\nDeletando a raiz da subárvore esquerda (valor: {valor_esquerda})")
    raiz = deletar(raiz, valor_esquerda)
    print("Árvore após deletar a raiz da subárvore esquerda (percurso em nível):")
    em_nivel(raiz)
else:
    print("\n\nSubárvore esquerda vazia, não há o que deletar.")


if raiz and raiz['direita']:
    valor_direita = raiz['direita']['valor']
    print(f"\n\nDeletando a raiz da subárvore direita (valor: {valor_direita})")
    raiz = deletar(raiz, valor_direita)
    print("Árvore após deletar a raiz da subárvore direita (percurso em nível):")
    em_nivel(raiz)
else:
    print("\n\nSubárvore direita vazia, não há o que deletar.")