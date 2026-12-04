"""Практика 3.2. Конъюнкция и дизъюнкция."""


def show_conjunction(a, b):
    """Вывести yes, только если оба сравнения истинны."""
    if a == 1 and b == 2:
        print("yes")


def show_disjunction(a, b):
    """Вывести yes при наличии нуля, иначе no."""
    if a == 0 or b == 0:
        print("yes")
    else:
        print("no")


def main():
    # Пункт 1: конъюнкция.
    a = 1
    b = 2
    show_conjunction(a, b)
    # Пункт 2: дизъюнкция; исходные значения те же.
    show_disjunction(a, b)


if __name__ == "__main__":
    main()
