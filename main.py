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

def manual_input(rows, cols):
    matrix = []

    for i in range(rows):
        row = []

        for j in range(cols):
            while True:
                try:
                    value = int(input(
                        f"Введите элемент [{i}][{j}]: "
                    ))

                    row.append(value)
                    break

                except ValueError:
                    print("Введите целое число.")

        matrix.append(row)

    return matrix

def random_input(rows, cols):
    matrix = []

    for i in range(rows):
        row = []

        for j in range(cols):
            row.append(random.randint(0, 100))

        matrix.append(row)

    return matrix

if __name__ == "__main__":
    main()