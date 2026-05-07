from random import randint

n = int(input("Введите количество строк n: "))
m = int(input("Введите количество столбцов m: "))
array_2d = []
count_7 = 0

for i in range(n):
    row = []
    for j in range(m):
        value = randint(0, 9)
        row.append(value)
        if value == 7:
            count_7 += 1
    array_2d.append(row)

print(f"Двумерный массив {n}x{m}:")
for row in array_2d:
    for value in row:
        print(value, end=" ")
    print()

print(f"Число 7 встречается {count_7} раз(а).")