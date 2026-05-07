n = int(input("Введите целое число n: "))
i = 1
sum_cubes = 0
while i <= n:
    sum_cubes += i ** 3
    i += 1
print("Сумма кубов от 1 до", n, "=", sum_cubes)
