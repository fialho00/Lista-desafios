import time

n1 = int(input("Digite um número: "))
n2 = int(input("Digite um número: "))
n3 = int(input("Digite um número: "))

max = max(n1, n2, n3)
print(max)
12









lista_nomes = [
    'Ana', 'Bruno', 'Carla', 'Daniel', 'Eduarda', 'Felipe', 'Gabriela', 'Henrique', 'Iara', 'João',
    'Kátia', 'Leonardo', 'Márcia', 'Nivaldo', 'Olívia', 'Paulo', 'Quitéria', 'Ricardo', 'Sandra', 'Tiago',
    'Úrsula', 'Vitor', 'Wagner', 'Xuxa', 'Yuri', 'Zeca', 'Aline', 'Beto', 'Caio', 'Dora',
    'Enzo', 'Fabiana', 'Guilherme', 'Helena', 'Ícaro', 'Júlia', 'Kevin', 'Larissa', 'Murilo', 'Natália',
    'Otávio', 'Patrícia', 'Queiroz', 'Renata', 'Samuel', 'Tatiana', 'Uriel', 'Vanessa', 'William', 'Xavier',
    'Yago', 'Zuleica', 'Alice', 'Bernardo', 'Catarina', 'Douglas', 'Elisa', 'Fernando', 'Glória', 'Hugo',
    'Isabela', 'Jonas', 'Kelly', 'Lucas', 'Mirella', 'Nelson', 'Ofélia', 'Pedro', 'Raquel', 'Sérgio',
    'Talita', 'Ulysses', 'Valentina', 'Walter', 'Yasmim', 'Zilda', 'Adriano', 'Beatriz', 'Cláudio', 'Diana',
    'Erick', 'Flávia', 'Gustavo', 'Hilda', 'Igor', 'Joana', 'Kauã', 'Letícia', 'Mauro', 'Nicole',
    'Orlando', 'Priscila', 'Ronaldo', 'Sabrina', 'Túlio', 'Umar', 'Verônica', 'Wilson', 'Yan', 'Zoraide'
]
n = 0

n1 = []

for i, name in enumerate(lista_nomes):
    
    n = n + 1
    print(n, name)
    time.sleep(1)


