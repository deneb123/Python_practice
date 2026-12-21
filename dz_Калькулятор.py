try:
    num_1 = int(input("Введите первое число: "))
    num_2 = int(input("Введите второе число: "))
except ValueError:
    print("Ошибка: введено нечисловое значение!")
    exit()

message = '''
+: Сложение
-: Вычитание
/: Деление
*: Умножение
'''

operation = input(message)

if operation == '+':
    result = num_1 + num_2

elif operation == '-':
    result = num_1 - num_2

elif operation == '/':
    try:
        result = num_1 / num_2
    except ZeroDivisionError:
        print("Ошибка: деление на ноль!")
        exit()

elif operation == '*':
    result = num_1 * num_2

print("Результат:", result)



