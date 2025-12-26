import re

with open("./files/Text.txt", "r", encoding="utf-8") as file:
    text = file.read()

words = re.findall(r"[A-Za-zА-Яа-яЁё]+", text)
max_length = max(len(word) for word in words)

longest_words = {word for word in words if len(word) == max_length}

print("Самое длинное слово(а) в тексте:", end=' ')
for word in longest_words:
    print(word, end=', ')

print(f"Количество символов - {max_length}")
