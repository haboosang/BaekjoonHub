result = 0
N, M = map(int, input().split())
guitar = [list(map(int, input().split())) for _ in range(M)]
compare = [
    min(row[0] for row in guitar),
    min(row[1] for row in guitar)
]
if compare[0] < compare[1]*6:
    while N > 6:
        result += compare[0]
        N -= 6
    if compare[0] < compare[1]*N:
        result += compare[0]
    else:
        result += compare[1]*N
else:
    while N > 0:
        result += compare[1]
        N -= 1
print(result)