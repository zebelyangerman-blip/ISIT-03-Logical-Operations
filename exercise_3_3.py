"""Практика 3.3. Сравнение двух целых чисел через if-elif-else."""


def read_integer(prompt):
    """Читать целое число, повторяя запрос после ошибки формата."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Ошибка: введите целое число, например -2, 0 или 5.")


def compare_numbers(a, b):
    """Вернуть текст сравнения двух целых чисел."""
    if a == b:
        return "равны"
    elif a < b:
        return "число a меньше b"
    else:
        return "число a больше b"


def main():
    # Пункты 1–2: пользовательский ввод.
    try:
        a = read_integer("Введите целое число a: ")
        b = read_integer("Введите целое число b: ")
    except (EOFError, KeyboardInterrupt):
        print("\nВвод отменён.")
        return
    # Пункт 3: три ветви сравнения.
    print(compare_numbers(a, b))


if __name__ == "__main__":
    main()
