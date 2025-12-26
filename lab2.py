import math

model = []
observe = []
count = 0

with open("./files/Curve.txt", "r") as file:
    next(file)
    for line in file:
        m, o = map(float, line.split())
        model.append(m)
        observe.append(o)
        count += 1

sum_sq = 0
for i in range(count):
    sum_sq += ((model[i] - observe[i]) / observe[i]) ** 2

res = math.sqrt(sum_sq / count) * 100

print(f'Среднеквадратическое отклонение: {res:.1f}%')