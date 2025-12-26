import re
from collections import Counter

with open("./files/Text.txt", "r", encoding="utf-8") as file:
    text = file.read()

text = text.lower()
words = re.findall(r"[A-Za-zА-Яа-яЁё]+", text)

word_counts = Counter(words)
sorted_words = word_counts.most_common()

for word, count in sorted_words:
    print(f"{word} – {count}")
