try:
    num_1 = float(input("Введите первое число: "))
    num_2 = float(input("Введите второе число: "))

    result = num_1 / num_2
    print(result)

except ValueError:
    print("Ошибка: введено нечисловое значение!")

except ZeroDivisionError:
    # Срабатывает, если второе число равно нулю
    print("Ошибка: деление на ноль!")

finally:
    print("Работа программы завершена.")
