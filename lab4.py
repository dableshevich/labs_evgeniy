import itertools

points = []
with open("./files/Points.txt", "r", encoding="utf-8") as file:
    for line in file:
        x, y = map(float, line.split(', '))
        points.append((x, y))

max_area = 0
best_triangle = None

for p1, p2, p3 in itertools.combinations(points, 3):
    x1, y1 = p1
    x2, y2 = p2
    x3, y3 = p3

    area = abs(
    x1 * (y2 - y3) +
    x2 * (y3 - y1) +
    x3 * (y1 - y2)
    ) / 2

    if area > max_area:
        max_area = area
        best_triangle = (p1, p2, p3)

if best_triangle:
    p1, p2, p3 = best_triangle
    print(
        f"Наибольшая площадь у треугольника с вершинами "
        f"({p1[0]:g}, {p1[1]:g}) "
        f"({p2[0]:g}, {p2[1]:g}) "
        f"({p3[0]:g}, {p3[1]:g}). "
        f"Площадь = {max_area:g}"
    )
else:
    print("Невырожденный треугольник не найден")