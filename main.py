# Практическая работа №4
# Работа с двумерными массивами

import random

# Ввод размера массива
def input_size():
    while True:
        try:
            rows = int(input("Введите количество строк: "))
            cols = int(input("Введите количество столбцов: "))

            if rows > 0 and cols > 0:
                return rows, cols

            print("Размеры должны быть больше нуля.")

        except ValueError:
            print("Введите целые числа.")

def main():
    print("Программа для работы с двумерными массивами")


if __name__ == "__main__":
    main()