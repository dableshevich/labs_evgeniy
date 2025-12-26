old_word = input("Введите слово для замены: ")
new_word = input("Введите новое слово: ")

with open("./files/Text.txt", "r", encoding="utf-8") as file:
    original_text = file.read()


count_replacements = original_text.count(old_word)
modified_text = original_text.replace(old_word, new_word)
length_diff = (len(new_word) - len(old_word)) * count_replacements


print("\nИсходный текст:")
print(original_text)

print("\nИзменённый текст:")
print(modified_text)

print(f"\nКоличество замен: {count_replacements}")

if length_diff > 0:
    print(f"Текст увеличился на {length_diff} букв")
elif length_diff < 0:
    print(f"Текст уменьшился на {abs(length_diff)} букв")
else:
    print("Длина текста не изменилась")
