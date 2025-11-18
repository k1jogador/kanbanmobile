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

par = True
y = (N - 1) // 2
x = (M - 1) // 2


while par:
    par = False
    if (x + 1 <= M) and bandeja[y][x] + bandeja[y][x + 1] % 2 == 0 and bandeja[y][x] <= bandeja[y][x + 1]:
        bandeja[y][x] = bandeja[y][x] + 1



print(bandeja)

