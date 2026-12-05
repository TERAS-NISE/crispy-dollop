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
            row.append(random.randint(-100, 100))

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

def functions_menu(matrix):
    while True:
        print("\n--- ВЫПОЛНЕНИЕ ФУНКЦИЙ ---")
        print("а. Возведение элементов в квадрат")
        print("б. Строка с наибольшей суммой")
        print("в. Сумма главной диагонали")
        print("г. Координаты максимального элемента")
        print("д. Сумма положительных элементов строк без нулей")
        print("0. Назад")

        choice = input("Выберите функцию: ").lower()

        if choice == "а":
            matrix = square_elements(matrix)
            print("Элементы возведены в квадрат.")
            show_matrix(matrix)

        elif choice == "б":
            index, result = max_sum_row(matrix)
            print(f"Строка: {index + 1}")
            print(f"Сумма: {result}")

        elif choice == "в":
            print("Сумма главной диагонали:",
                  diagonal_sum(matrix))

        elif choice == "г":
            value, row, col = max_element_position(matrix)
            print("Максимальный элемент:", value)
            print("Строка:", row + 1)
            print("Столбец:", col + 1)

        elif choice == "д":
            print("Искомая сумма:",
                  positive_sum_without_zero_rows(matrix))

        elif choice == "0":
            return matrix

        else:
            print("Неверный пункт меню.")

def main():
    matrix = None
    rows = 0
    cols = 0

    while True:
        print("\n========== ГЛАВНОЕ МЕНЮ ==========")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр массива")
        print("4. Выполнение функций")
        print("5. Выход")

        choice = input("Выберите пункт меню: ")

        if choice == "1":
            rows, cols = input_size()
            matrix = None
            print("Размер массива сохранен.")

        elif choice == "2":
            if rows == 0 or cols == 0:
                print("Сначала задайте размер массива.")
                continue

            new_matrix = create_matrix_menu(rows, cols)

            if new_matrix is not None:
                matrix = new_matrix
                print("Массив успешно создан.")

        elif choice == "3":
            show_matrix(matrix)

        elif choice == "4":
            if matrix is None:
                print("Сначала создайте массив.")
            else:
                matrix = functions_menu(matrix)

        elif choice == "5":
            print("Программа завершена.")
            break

        else:
            print("Неверный пункт меню.")

if __name__ == "__main__":
    main()