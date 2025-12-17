# Запрашиваем количество строк с проверкой
while True:
    try:
        n = int(input("Введите количество строк: "))
        if n > 0:
            break
        print("Число должно быть положительным.")
    except ValueError:
        print("Ошибка! Введите целое число.")

# Запрашиваем строки
lines = []
for i in range(n):
    line = input(f"Строка {i+1}: ")
    lines.append(line)

# Объединяем все строки в один текст
text = ' '.join(lines)

# Разделяем на слова (непробельные последовательности символов)
words = text.split()

# Используем множество для подсчета уникальных слов
unique_words = set(words)

# Выводим результат
print(f"\nОбщее количество слов: {len(words)}")
print(f"Количество различных слов: {len(unique_words)}")