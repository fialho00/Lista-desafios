n1 = float(input("Digite um número: "))
taxa = float(input("Digite uma taxa: "))
tempo = int(input("Digite um tempo em meses: "))
taxa = taxa/100
juros = n1 * taxa * tempo
print(juros)