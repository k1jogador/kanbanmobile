partidas = int(input())
listaChocolates = []

for i in range(0,partidas,1):
    entrada = input().split()
    caixa = 0
    chocolate = 0
    L = int(entrada[0])
    A = int(entrada[1])
    B = int(entrada[2])
    pegar = A
    while caixa < L and pegar <= B:
        caixa = caixa + pegar
        chocolate += 1
        pegar += 1
    listaChocolates.append(chocolate)
    
for chocolate in listaChocolates:
    print(chocolate)


    