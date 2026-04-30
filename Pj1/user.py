while True:
    print(30*"-", "Bem Vindo Ao Sistema de Sorteios", 30*"-")
    print('1. Soma')
    print('2. Subtração')
    print('3. Multiplicação')
    print('4. Divisão')
    print('5. Porcentagem')
    opcao = input('Digite a operação: (+, -, x, /, %)')
    lista_somar = []



    match opcao:
        
        case '+':
            n1= int(input("Digite um número: "))
            n2= int(input("Digite outro número: "))

            while True:
                opcao = input("Deseja adicionar outro número? (S - sim | N - Não)").lower()
                n= int(input("Digite outro número: "))
                lista_somar.append(n)
                    
            


        case '-':
            pass
        case 'x':
            pass
        case '/':
            pass
        case '%':
            pass
        case _:
            print("Digite uma operação válida")