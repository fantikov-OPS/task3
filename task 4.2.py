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