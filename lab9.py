import re

text = input("Введите текст: ")

clean_text = re.sub(r"[^A-Za-zА-Яа-яЁё]", "", text).lower()

if clean_text == clean_text[::-1]:
    print("Текст является палиндромом")
else:
    print("Текст не является палиндромом")
