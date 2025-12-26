import random


print("Введите числа через пробел (N A B): ")
N, A, B = map(int, input().split())

res = []
for _ in range(N):
    a = random.uniform(A, B)
    res.append(round(a, 2))

for i in range(N):
    print(f'{i+1}) {res[i]}')
