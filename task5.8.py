from random import randint
n = int(input("Введите количество строк n: "))
m = int(input("Введите количество столбцов m: "))
A = []
for i in range(n):
    row = []
    for j in range(m):
        value = randint(0, 20)
        row.append(value)
    A.append(row)

total_sum = 0
for i in A:
    for value in row:
        total_sum += value

avg = total_sum / (n * m)
count = 0
for i, row in enumerate(A):
    for j, value in enumerate(row):
        print(j , value)
        if value > avg and (i + j) % 2 == 0:
            count += 1

print("Матрица A", n, "x", m, ":")
for row in A:
    for value in row:
        print(value, end=" ")
    print()

print("Среднее арифметическое элементов:", avg)
print("Количество подходящих элементов:", count)