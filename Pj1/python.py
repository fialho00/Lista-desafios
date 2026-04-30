import os
os.system("cls")



print("Boletim Escolar")
lista_notas = []



nome = input("Digite o nome do aluno: ").title
turma = input("Digite o nome da turma: ").upper



notas = input("Digite uma nota do aluno: ")
notas = float(notas)
lista_notas.append(notas)
print(lista_notas)



while True:
    opcao = print("Deseja adicionar mais notas? (S - sim | N - não)")

    match opcao:



        case "S":
            notas = input("Digite uma nota do aluno: ")
            notas = float(notas)
            lista_notas.append(notas)
            print(lista_notas)



        case "N":
            media = sum(lista_notas), len(lista_notas)
            print("Sua média é: ",media)
            break
        


        case _:
            print("Opção inválida!!")




