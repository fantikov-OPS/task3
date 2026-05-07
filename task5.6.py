from random import randint

n = int(input("Введите размерность матрицы n: "))

matrix = []
sum_div_by_3 = 0

for i in range(n):
    row = []
    for j in range(n):
        value = randint(0, 10)
        row.append(value)
        if value % 3 == 0:
            sum_div_by_3 += value
    matrix.append(row)
    
print(matrix)
print(sum_div_by_3)