operations = {
    '+': lambda x,y: x + y,
    '-': lambda x,y: x - y,
    '*': lambda x,y: x * y,
    '/': lambda x,y: x / y,
}

arr = [int(i) for i in input("Введите числа через пробел: ").split()]
op = input('введите операцию (+-*/): ')

res = arr[0]
for i in range(1, len(arr)):
    new_res = operations[op](res, arr[i])
    print(res, op, arr[i], "=", new_res)
    res = new_res
print("Ответ: ", res)

    