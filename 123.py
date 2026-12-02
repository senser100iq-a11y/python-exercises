try:
    n = int(input("Введите натуральное число n: "))

    if n <= 0:
        raise ValueError("Число должно быть натуральным и больше нуля.")

    print("Подходящие значения q:")

    for q in range(1, n + 1):
        if n % (q ** 2) == 0 and n % (q ** 3) != 0:
            print(q)

except ValueError as error:
    print("Ошибка:", error)
