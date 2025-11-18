N, M = int(), int()

N , M = tuple(input().split())
N , M = int(N) , int(M)

bandeja = []

for i in range(0, N , 1):
    bandeja.append([])
    linha = input().split()
    for z in linha:
        bandeja[i].append(int(z))

print(bandeja)


for y in range(0,N,1):
    for x in range(0,M,1):
        
        if x == 1 and y == 1:
            print(bandeja[y][x])

        if y + 1 < N: 
            if ((bandeja[y][x] + bandeja[y + 1][x]) % 2) == 0:
                if bandeja[y][x] >= bandeja[y + 1][x]:
                    bandeja[y][x] += 1
 
                else:
                    bandeja[y + 1][x] += 1

        if y - 1 >= 0:  
            if ((bandeja[y][x] + bandeja[y - 1][x] % 2) == 0):

                if bandeja[y][x] >= bandeja[y - 1][x]:
                    bandeja[y][x] += 1
                else: 
                    bandeja[y - 1][x] += 1


        



        if x + 1 < N:  
            if ((bandeja[y][x] + bandeja[y][x + 1]) % 2) == 0:
                if bandeja[y][x] >= bandeja[y][x + 1]:
                    bandeja[y][x] += 1

                else: 
                    bandeja[y][x + 1] += 1

        if x - 1 >= 0:  
            if ((bandeja[y][x] + bandeja[y][x - 1]) % 2) == 0:
                if bandeja[y][x] >= bandeja[y][x - 1]:
                    bandeja[y][x] += 1

                else:
                    bandeja[y][x - 1] += 1


print(bandeja)

