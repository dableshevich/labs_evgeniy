total = 0.0
count = 0

while True:
    user_input = input("Введите число (или 'exit' для выхода): ").strip()
    
    if user_input.lower() == "exit":
        print("Вы вышли из программы. Нажмите любую клавишу, чтобы закрыть консоль.")
        break
    

    number = float(user_input)
    total += number
    count += 1
    print(f"Сумма всех введенных чисел: {total}")
    print(f"Среднее арифметическое: {total / count}")

