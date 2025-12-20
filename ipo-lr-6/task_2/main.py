# Роман Ковальчук Вариант 5
import random

rows = random.randint(4, 8)
cols = random.randint(4, 8)
values = [-3, -5, -2, -12, 0, 15, 4, 7, 2]

# Заполняем матрицу случайными значениями из списка
matrix = [[random.choice(values) for _ in range(cols)] for _ in range(rows)]

#  Выводим матрицу
print("Матрица:")
for row in matrix:
    print(' '.join(map(str, row)))

# Сумма отрицательных элементов
neg_sum = sum(elem for row in matrix for elem in row if elem < 0)

print(f"\nСумма отрицательных: {neg_sum}")
