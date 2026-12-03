N, r, c = map(int, input().split())
result = 0
N = 2**N
while N > 1:
    result += (r//(N/2) *2 + (c//(N/2)))*N*N/4
    r %= N/2
    c %= N/2
    N /= 2
print(int(result))