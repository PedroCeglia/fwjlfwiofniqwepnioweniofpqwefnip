import random

tamanho = 100
lista = [random.randint(0, tamanho) for _ in range(tamanho)]

with open("numeros_aleatorios_2.txt", "w") as arquivo:
    for numero in lista:
        arquivo.write(f"{numero}\n")