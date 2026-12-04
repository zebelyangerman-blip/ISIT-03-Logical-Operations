"""Практика 3.7. Разветвлённый алгоритм внутри цикла for."""


def print_names_ending_in_a(students):
    """Напечатать имена на латинскую a; остальные пропустить."""
    for name in students:
        # Проверка непустой строки предотвращает IndexError для "".
        if name and name[-1] == "a":
            print(name)


def main():
    # Пункт 1: имена и латинская a взяты из примера преподавателя.
    students = ["Ilya", "Galina", "Timur", "Vasya", "Katya"]
    # Пункт 2: для неподходящего имени никаких действий нет.
    print_names_ending_in_a(students)


if __name__ == "__main__":
    main()
