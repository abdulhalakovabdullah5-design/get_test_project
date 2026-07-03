import time
import random

while True:
    print("1. Сложение(+)")
    print("2. Деление(/)")
    print("3. Вычитание(-)")

    user_menu = input("Введите ваше действие: ")
    try:
        match user_menu:
            case "1":
                user_num_1 = float(input("Введите первое число: "))
                user_num_2 = float(input("Введите второе число: "))
                result = user_num_1 + user_num_2
                print(f"Результат сложение: {result}")
                time.sleep(1)
            case "2":
                user_num_1 = float(input("Введите первое число: "))
                user_num_2 = float(input("Введите второе число: "))
                result = user_num_1 / user_num_2
                print(f"Результат деление: {result}")
                time.sleep(1)
            case "3":
                user_num_1 = float(input("Введите первое число: "))
                user_num_2 = float(input("Введите второе число: "))
                result = user_num_1 - user_num_2
                print(f"Результат: {result}")
                time.sleep(1)
            case _:
                print("Что-то не так!")
    except ValueError:
        print("Ошибка!")
    except ZeroDivisionError:
        print("Число нельзя делить на ноль!")
    except TypeError:
        print("Ошибка!")