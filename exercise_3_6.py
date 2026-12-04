"""Практика 3.6. Сортировка имён по возрастанию."""


def sort_students(students):
    """Вернуть новый список имён в стандартном порядке sorted."""
    return sorted(students)


def main():
    # Пункт 1: учебные данные из примера.
    students = ["Ilya", "Galina", "Timur", "Vasya", "Katya"]
    # Пункт 2: sorted создаёт новый список, исходный не меняется.
    print(sort_students(students))


if __name__ == "__main__":
    main()
