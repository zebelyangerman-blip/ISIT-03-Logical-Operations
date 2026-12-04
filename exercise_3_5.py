"""Практика 3.5. Вывод имён из пяти символов через for."""


def print_five_letter_names(students):
    """Напечатать только строки длиной ровно пять символов."""
    for name in students:
        if len(name) == 5:
            print(name)


def main():
    # Пункт 1: учебный список из примера преподавателя.
    students = ["Ilya", "Galina", "Timur", "Vasya", "Katya"]
    # Пункт 2: цикл for и проверка длины.
    print_five_letter_names(students)


if __name__ == "__main__":
    main()
