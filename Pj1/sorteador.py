import time
import os
import random

lista_nomes = []
lista_sorteados = []
print(30*"-", "Bem Vindo Ao Sistema de Sorteios", 30*"-")

while True:

    nome = input("Nome a ser sorteado: ")
    opcao = input("Deseja adicionar outro nome ? (digite não - N -- se quiser sair)")
    lista_nomes.append(nome)
    if opcao == "n":
        break

while True:
    if not lista_nomes:
        print("A lista está vazia")
        break
    else:
        nome_sorteado = random.choice(lista_nomes)
        lista_nomes.remove(nome_sorteado)
        os.system('cls')


for i in range(5, 0, -1):
    time.sleep(1)
    os.system('cls')
    print("Contagem em .... ", i)

print()


























