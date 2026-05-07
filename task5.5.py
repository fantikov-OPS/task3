A = int(input("Введите A: "))
B = int(input("Введите B (A < B): "))
N = B - A + 1

for x in range(A, B + 1):
    print(x, end=" ")
print("\nКоличество N:", N)