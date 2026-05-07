"""
Решения 5 задач.
Для каждой задачи:
1) решение через while
2) решение через for (с параметром / range)
"""


# -----------------------------
# 1) Новый список: каждый элемент * -2
# -----------------------------
numbers_1 = [3, -1, 0, 7, 4]

# 1.1 while
result_1_while = []
i = 0
while i < len(numbers_1):
    result_1_while.append(numbers_1[i] * -2)
    i += 1

print("1) while:", result_1_while)

# 1.2 for
result_1_for = []
for i in range(len(numbers_1)):
    result_1_for.append(numbers_1[i] * -2)

print("1) for  :", result_1_for)


# -----------------------------
# 2) Подсчитать количество четных чисел
# -----------------------------
numbers_2 = [10, 3, 4, 7, 8, 11, 14, 15]

# 2.1 while
even_count_while = 0
i = 0
while i < len(numbers_2):
    if numbers_2[i] % 2 == 0:
        even_count_while += 1
    i += 1

print("2) while:", even_count_while)

# 2.2 for
even_count_for = 0
for i in range(len(numbers_2)):
    if numbers_2[i] % 2 == 0:
        even_count_for += 1

print("2) for  :", even_count_for)


# -----------------------------
# 3) Добавить к каждому ключу длину ключа
# -----------------------------
data_3_base = {
    "test": "test value",
    "europe": "eur",
    "dollar": "usd",
    "ruble": "rub",
}

# 3.1 while
data_3_while = data_3_base.copy()
keys_while = list(data_3_while.keys())
i = 0
while i < len(keys_while):
    old_key = keys_while[i]
    new_key = old_key + str(len(old_key))
    data_3_while[new_key] = data_3_while[old_key]
    del data_3_while[old_key]
    i += 1

print("3) while:", data_3_while)

# 3.2 for
data_3_for = data_3_base.copy()
keys_for = list(data_3_for.keys())
for i in range(len(keys_for)):
    old_key = keys_for[i]
    new_key = old_key + str(len(old_key))
    data_3_for[new_key] = data_3_for[old_key]
    del data_3_for[old_key]

print("3) for  :", data_3_for)


# -----------------------------
# 4) Сдвиг списка на 1 элемент влево
# -----------------------------
numbers_4 = [1, 2, 3, 4, 5]

# 4.1 while
shifted_while = []
i = 1
while i < len(numbers_4):
    shifted_while.append(numbers_4[i])
    i += 1
if len(numbers_4) > 0:
    shifted_while.append(numbers_4[0])

print("4) while:", shifted_while)

# 4.2 for
shifted_for = []
for i in range(1, len(numbers_4)):
    shifted_for.append(numbers_4[i])
if len(numbers_4) > 0:
    shifted_for.append(numbers_4[0])

print("4) for  :", shifted_for)


# -----------------------------
# 5) Список Фибоначчи из 15 элементов
# -----------------------------
n = 15

# 5.1 while
fib_while = []
i = 0
while i < n:
    if i == 0 or i == 1:
        fib_while.append(1)
    else:
        fib_while.append(fib_while[i - 1] + fib_while[i - 2])
    i += 1

print("5) while:", fib_while)

# 5.2 for
fib_for = []
for i in range(n):
    if i == 0 or i == 1:
        fib_for.append(1)
    else:
        fib_for.append(fib_for[i - 1] + fib_for[i - 2])

print("5) for  :", fib_for)


# -----------------------------
# 5.06) Ученики: средний балл > 4
# -----------------------------
pupils = [
    {
        "firstname": "Masha",
        "Group": 42,
        "physics": 7,
        "informatics": 6,
        "history": 8,
    },
    {
        "firstname": "Sasha",
        "Group": 41,
        "physics": 3,
        "informatics": 4,
        "history": 4,
    },
    {
        "firstname": "Dima",
        "Group": 42,
        "physics": 5,
        "informatics": 5,
        "history": 2,
    },
]

subjects = ["physics", "informatics", "history"]

print("\n5.06) Ученики со средним баллом > 4:")
for pupil in pupils:
    total = 0
    for subject in subjects:
        total += pupil[subject]
    average = total / len(subjects)

    if average > 4:
        print(
            f"Имя: {pupil['firstname']}, "
            f"Группа: {pupil['Group']}, "
            f"Средний балл: {average:.2f}"
        )


# -----------------------------
# 5.07) Игра: угадай число
# -----------------------------
import random

print("\n5.07) Игра 'Угадай число'")
left = int(input("Введите начало диапазона: "))
right = int(input("Введите конец диапазона: "))

if left > right:
    left, right = right, left

attempts = int(input("Введите количество попыток: "))
secret_number = random.randint(left, right)

is_winner = False
for attempt in range(1, attempts + 1):
    guess = int(input(f"Попытка {attempt}/{attempts}. Ваше число: "))

    if guess == secret_number:
        print("You are the winner")
        is_winner = True
        break
    elif guess < secret_number:
        print("Загаданное число больше")
    else:
        print("Загаданное число меньше")

if not is_winner:
    print(f"You are the loser. Правильное число: {secret_number}")
