temp = tuple(input().split())
obj = int(temp[0])

barraca = {}

tipos = input().split()
precos = input().split()
for i in range(1,obj+1,1):
    barraca[i] = (tipos[i-1], precos[i-1])

visitas = int(input())

clientes = []

for i in input().split():
    barracaKeys = list(barraca.keys())
    i = int(i)
    if i == 0 and len(barracaKeys) > 0 :
        compra = barracaKeys[0]
        for i in barracaKeys:
            if compra[1] > barracaKeys[i][1]:   
                compra = barracaKeys[i]
            elif compra[1] == barracaKeys[i][1]:
                if compra[0] < barracaKeys[i][0]:
                    compra = barracaKeys[i]
    elif i > 0 and len(barracaKeys) > 0 :
    


