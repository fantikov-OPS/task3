n = int(input("Введите n: "))
m = int(input("Введите m: "))
sum_cubes_nm = 0
for k in range(n, m + 1):
    sum_cubes_nm += k ** 3
print("Сумма кубов от", n, "до", m, "=", sum_cubes_nm)