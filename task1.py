Python 3.13.15 (tags/v3.13.15:4061bc4, Aug  5 2026, 13:05:39) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.

n = int(input("Введите натуральное число n: "))

print("Подходящие значения q:")

for q in range(1, n + 1):
    if n % (q ** 2) == 0 and n % (q ** 3) != 0:
        print(q)

SyntaxError: multiple statements found while compiling a single statement
>>> 
==== RESTART: C:/Users/Timur/AppData/Local/Programs/Python/Python313/678.py ====
Введите натуральное число n: 27
Подходящие значения q:
>>> 4
4
>>> 6
6
>>> 2 6
SyntaxError: invalid syntax
>>> 3
3
>>> 5
5
>>> 1
1
>>> 2
2
>>> 
==== RESTART: C:/Users/Timur/AppData/Local/Programs/Python/Python313/678.py ====
Введите натуральное число n: 72
Подходящие значения q:
3
6
>>> 
==== RESTART: C:/Users/Timur/AppData/Local/Programs/Python/Python313/678.py ====
Введите натуральное число n: 152
Подходящие значения q:
>>> 
==== RESTART: C:/Users/Timur/AppData/Local/Programs/Python/Python313/678.py ====
Введите натуральное число n: 908
Подходящие значения q:
2
>>> 
==== RESTART: C:/Users/Timur/AppData/Local/Programs/Python/Python313/678.py ====
Введите натуральное число n: 72
Подходящие значения q:
3
6
