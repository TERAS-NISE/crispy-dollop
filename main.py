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

def create_matrix_menu(rows, cols):
    while True:
        print("\n--- СОЗДАНИЕ МАССИВА ---")
        print("1. Ручное заполнение")
        print("2. Автоматическое заполнение")
        print("0. Назад")

        choice = input("Выберите способ: ")

        if choice == "1":
            return manual_input(rows, cols)

        elif choice == "2":
            return random_input(rows, cols)

        elif choice == "0":
            return None

        else:
            print("Неверный пункт меню.")

def show_matrix(matrix):
    if matrix is None:
        print("Массив еще не создан.")
        return

    print("\nДВУМЕРНЫЙ МАССИВ:")

    for row in matrix:
        for element in row:
            print(f"{element:5}", end="")

        print()

def square_elements(matrix):
    return [
        [element ** 2 for element in row]
        for row in matrix
    ]

def max_sum_row(matrix):
    sums = [sum(row) for row in matrix]

    index = sums.index(max(sums))

    return index, sums[index]

def diagonal_sum(matrix):
    total = 0

    for i in range(min(len(matrix), len(matrix[0]))):
        total += matrix[i][i]

    return total

def max_element_position(matrix):
    max_value = matrix[0][0]
    max_row = 0
    max_col = 0

    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j] > max_value:
                max_value = matrix[i][j]
                max_row = i
                max_col = j

    return max_value, max_row, max_col

def positive_sum_without_zero_rows(matrix):
    total = 0

    for row in matrix:
        if 0 not in row:
            for element in row:
                if element > 0:
                    total += element

    return total


if __name__ == "__main__":
    main()