import re
import string

# 1) Найти самое длинное слово в предложении (с учетом знаков препинания)
sentence = input("1) Введите предложение: ")

# Вариант 1
cleaned_1 = sentence
for ch in string.punctuation + "«»—…":
    cleaned_1 = cleaned_1.replace(ch, " ")
words_1 = cleaned_1.split()
longest_1 = max(words_1, key=len, default="")
print("Самое длинное слово (вариант 1):", longest_1)

# Вариант 2
words_2 = re.findall(r"[A-Za-zА-Яа-яЁё0-9]+", sentence)
longest_2 = max(words_2, key=len, default="")
print("Самое длинное слово (вариант 2):", longest_2)

# Вариант 3
current = ""
longest_3 = ""
for ch in sentence + " ":
    if ch.isalnum() or ch in "Ёё":
        current += ch
    else:
        if len(current) > len(longest_3):
            longest_3 = current
        current = ""
print("Самое длинное слово (вариант 3):", longest_3)


# 2) Удалить повторяющиеся символы и все пробелы
text = input("\n2) Введите строку: ")

# Вариант 1
seen = set()
result_1 = []
for ch in text:
    if ch == " ":
        continue
    if ch not in seen:
        seen.add(ch)
        result_1.append(ch)
print("Без повторов и пробелов (вариант 1):", "".join(result_1))

# Вариант 2
no_spaces = text.replace(" ", "")
result_2 = "".join(dict.fromkeys(no_spaces))
print("Без повторов и пробелов (вариант 2):", result_2)

# Вариант 3
result_3 = ""
for ch in text:
    if ch != " " and ch not in result_3:
        result_3 += ch
print("Без повторов и пробелов (вариант 3):", result_3)


# 3) Посчитать количество строчных и прописных английских букв
line = input("\n3) Введите строку: ")

# Вариант 1
lower_1 = sum(1 for ch in line if "a" <= ch <= "z")
upper_1 = sum(1 for ch in line if "A" <= ch <= "Z")
print("Английские буквы (вариант 1): lower =", lower_1, ", upper =", upper_1)

# Вариант 2
lower_2 = 0
upper_2 = 0
for ch in line:
    if ch.isascii() and ch.isalpha():
        if ch.islower():
            lower_2 += 1
        elif ch.isupper():
            upper_2 += 1
print("Английские буквы (вариант 2): lower =", lower_2, ", upper =", upper_2)


# 4) Срезы и отдельные символы строки
source = input("\n4) Введите строку для срезов: ")

# 1. Строка, равная третьему символу введенной строки
third_char = source[2:3]
print("1)", third_char)

# 2. Строка, равная предпоследнему символу введенной строки
pre_last_char = source[-2:-1]
print("2)", pre_last_char)

# 3. Строка, равная первым пяти символам введенной строки
first_five = source[:5]
print("3)", first_five)

# 4. Строка без последних двух символов
without_last_two = source[:-2]
print("4)", without_last_two)

# 5. Символы с четными индексами: 0, 2, 4, ...
even_index_chars = source[::2]
print("5)", even_index_chars)

numbers = [1,2,35,52,51]
sum_gt_10 = 0
i = 0
while i < len(numbers):
    if numbers[i] > 10:
        sum_gt_10 += numbers[i]
    i += 1
print("Сумма чисел больше 10:", sum_gt_10)

total = 0
value = input("Введите число или 'стоп': ")
while value.lower() != "стоп":
    if value and value.isdigit():
        num = float(value)
        if num % 5 != 0:
            total += num
        value = input("Введите число или 'стоп': ")
    else:
        print('Не число')
        value = input("Введите число или 'стоп': ")
print("Сумма (без чисел, кратных 5):", total)


from random import randint
r = 0
while r != 7:
    r = randint(1,10)
    print(r)

n = int(input("Введите n: "))
m = int(input("Введите m: "))
sum_cubes_nm = 0
for k in range(n, m + 1):
    sum_cubes_nm += k ** 3
print("Сумма кубов от", n, "до", m, "=", sum_cubes_nm)

from random import randint

n = int(input("Введите размерность матрицы n: "))
matrix = []
for i in range(n):
    row = []
    for j in range(n):
        row.append(randint(1, 9))
    matrix.append(row)
print(matrix)

for row in matrix:
    for value in row:
        print(value, end=" ")
    print()
    
    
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

last_names = ["Петрова", "Сидроров"]

for last_name in last_names:
    if last_name.startswith("П") and last_name.endswith("а"):
        print(last_name)

    if last_name[:1] == "П" and last_name[-1:] == "а":
        print(last_name)