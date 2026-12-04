"""Практика 3.4. Цикл while: уменьшение age до нуля."""


def countdown(age):
    """Напечатать значения от age до 1 и вернуть конечное значение 0."""
    if type(age) is not int or age < 0:
        raise ValueError("age должен быть неотрицательным целым числом.")
    while age != 0:
        print(age)
        age -= 1
    return age


def main():
    # Пункт 1: исходное значение из задания.
    age = 10
    # Пункт 2: десять итераций; после цикла age равен нулю.
    age = countdown(age)


if __name__ == "__main__":
    main()
