"""Проверки результатов, ветвей, границ и пользовательского ввода."""
import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import exercise_3_2 as logical
import exercise_3_3 as comparison
import exercise_3_4 as loop_while
import exercise_3_5 as loop_for
import exercise_3_6 as sorting
import exercise_3_7 as branching

STUDENTS = ["Ilya", "Galina", "Timur", "Vasya", "Katya"]


def output_of(function, *args):
    stream = io.StringIO()
    with redirect_stdout(stream):
        function(*args)
    return stream.getvalue()


class LogicalTests(unittest.TestCase):
    def test_conjunction_true(self):
        self.assertEqual(output_of(logical.show_conjunction, 1, 2), "yes\n")

    def test_conjunction_false_has_no_output(self):
        for a, b in [(0, 2), (1, 0), (0, 0)]:
            with self.subTest(a=a, b=b):
                self.assertEqual(output_of(logical.show_conjunction, a, b), "")

    def test_disjunction_true_branches(self):
        for a, b in [(0, 2), (1, 0), (0, 0)]:
            with self.subTest(a=a, b=b):
                self.assertEqual(output_of(logical.show_disjunction, a, b), "yes\n")

    def test_disjunction_false(self):
        self.assertEqual(output_of(logical.show_disjunction, 1, 2), "no\n")


class ComparisonTests(unittest.TestCase):
    def test_equal(self):
        for value in [0, -7, 10**30]:
            self.assertEqual(comparison.compare_numbers(value, value), "равны")

    def test_less(self):
        self.assertEqual(comparison.compare_numbers(-10, 2), "число a меньше b")

    def test_greater(self):
        self.assertEqual(comparison.compare_numbers(5, 1), "число a больше b")

    def test_integer_input_after_invalid_values(self):
        with patch("builtins.input", side_effect=["abc", "2.5", " -4 "]):
            stream = io.StringIO()
            with redirect_stdout(stream):
                number = comparison.read_integer("a: ")
        self.assertEqual(number, -4)
        self.assertEqual(stream.getvalue().count("Ошибка:"), 2)

    def test_eof_is_handled_by_main(self):
        with patch("builtins.input", side_effect=EOFError):
            self.assertIn("Ввод отменён.", output_of(comparison.main))


class WhileTests(unittest.TestCase):
    def test_ten_iterations_and_final_zero(self):
        stream = io.StringIO()
        with redirect_stdout(stream):
            final_age = loop_while.countdown(10)
        self.assertEqual(stream.getvalue(), "10\n9\n8\n7\n6\n5\n4\n3\n2\n1\n")
        self.assertEqual(final_age, 0)

    def test_zero_has_no_iterations(self):
        self.assertEqual(output_of(loop_while.countdown, 0), "")
        self.assertEqual(loop_while.countdown(0), 0)

    def test_one_iteration(self):
        self.assertEqual(output_of(loop_while.countdown, 1), "1\n")

    def test_invalid_start_does_not_loop_forever(self):
        for value in [-1, 1.5, "10", True]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                loop_while.countdown(value)


class NamesTests(unittest.TestCase):
    def test_five_letters_from_source(self):
        self.assertEqual(output_of(loop_for.print_five_letter_names, STUDENTS), "Timur\nVasya\nKatya\n")

    def test_five_letters_boundaries(self):
        self.assertEqual(output_of(loop_for.print_five_letter_names, ["", "Иван", "Антон", "Марина"]), "Антон\n")

    def test_empty_list_for_loop(self):
        self.assertEqual(output_of(loop_for.print_five_letter_names, []), "")

    def test_sorting_source(self):
        self.assertEqual(sorting.sort_students(STUDENTS), ["Galina", "Ilya", "Katya", "Timur", "Vasya"])

    def test_sorting_preserves_original(self):
        data = ["Vasya", "Ilya", "Vasya"]
        before = data.copy()
        self.assertEqual(sorting.sort_students(data), ["Ilya", "Vasya", "Vasya"])
        self.assertEqual(data, before)

    def test_sorting_empty(self):
        self.assertEqual(sorting.sort_students([]), [])

    def test_names_ending_in_a_source(self):
        self.assertEqual(output_of(branching.print_names_ending_in_a, STUDENTS), "Ilya\nGalina\nVasya\nKatya\n")

    def test_latin_a_is_distinct_from_cyrillic_and_uppercase(self):
        data = ["", "Anna", "Анна", "ANNА", "ANN A", "a"]
        self.assertEqual(output_of(branching.print_names_ending_in_a, data), "Anna\na\n")

    def test_empty_list_branching(self):
        self.assertEqual(output_of(branching.print_names_ending_in_a, []), "")


if __name__ == "__main__":
    unittest.main()
