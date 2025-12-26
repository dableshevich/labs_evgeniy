import itertools
import math

points = set()
with open("./files/Points.txt", "r", encoding="utf-8") as file:
    for line in file:
        x, y = map(float, line.split(', '))
        points.add((x, y))

min_dist = 10000000
pairs = []

for p1, p2 in itertools.combinations(points, 2):
    x1, y1 = p1
    x2, y2 = p2

    dist = abs(math.sqrt(
    (x2 - x1) ** 2 +
    (y2 - y1) ** 2
    ))

    if dist < min_dist:
        min_dist = dist
        pairs = [(p1, p2)]
    elif dist == min_dist:
        pairs.append((p1, p2))

print('самые ближайшие точки: ', end='') 
for item in pairs:
    print(item[0], item[1], end='; ', sep=' и ')
