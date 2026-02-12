# test_practice_test_4.py

import unittest
from practic_test_4 import (
    normalize_name,
    create_id_lookup,
    remove_duplicates_preserve_order,
    generate_fibonacci,
    matrix_diagonal_sum
)


class TestPracticeTest4(unittest.TestCase):

    # ---------------------------
    # Question 1 Tests
    # ---------------------------

    def test_normalize_name_basic(self):
        self.assertEqual(normalize_name("   sIpHo  "), "Sipho")

    def test_normalize_name_already_clean(self):
        self.assertEqual(normalize_name("Lerato"), "Lerato")

    def test_normalize_name_all_caps(self):
        self.assertEqual(normalize_name("THANDI"), "Thandi")

    def test_normalize_name_single_char(self):
        self.assertEqual(normalize_name("   a "), "A")

    def test_normalize_name_empty_string(self):
        self.assertEqual(normalize_name("   "), "")


    # ---------------------------
    # Question 2 Tests
    # ---------------------------

    def test_create_id_lookup_basic(self):
        data = ["Sipho", "Lerato", "Thandi", "Kobane"]
        expected = {
            "Sipho": 0,
            "Lerato": 1,
            "Thandi": 2,
            "Kobane": 3
        }
        self.assertEqual(create_id_lookup(data), expected)

    def test_create_id_lookup_empty(self):
        self.assertEqual(create_id_lookup([]), {})

    def test_create_id_lookup_single(self):
        self.assertEqual(create_id_lookup(["Solo"]), {"Solo": 0})


    # ---------------------------
    # Question 3 Tests
    # ---------------------------

    def test_remove_duplicates_basic(self):
        self.assertEqual(
            remove_duplicates_preserve_order([1, 2, 2, 3, 1, 4]),
            [1, 2, 3, 4]
        )

    def test_remove_duplicates_no_duplicates(self):
        self.assertEqual(
            remove_duplicates_preserve_order([1, 2, 3]),
            [1, 2, 3]
        )

    def test_remove_duplicates_all_duplicates(self):
        self.assertEqual(
            remove_duplicates_preserve_order([5, 5, 5, 5]),
            [5]
        )

    def test_remove_duplicates_empty(self):
        self.assertEqual(
            remove_duplicates_preserve_order([]),
            []
        )


    # ---------------------------
    # Question 4 Tests
    # ---------------------------

    def test_generate_fibonacci_7(self):
        self.assertEqual(
            generate_fibonacci(7),
            [0, 1, 1, 2, 3, 5, 8]
        )

    def test_generate_fibonacci_1(self):
        self.assertEqual(generate_fibonacci(1), [0])

    def test_generate_fibonacci_2(self):
        self.assertEqual(generate_fibonacci(2), [0, 1])

    def test_generate_fibonacci_zero(self):
        self.assertEqual(generate_fibonacci(0), [])

    def test_generate_fibonacci_large_small_check(self):
        result = generate_fibonacci(10)
        self.assertEqual(len(result), 10)
        self.assertEqual(result[-1], 34)


    # ---------------------------
    # Question 5 Tests
    # ---------------------------

    def test_matrix_diagonal_sum_3x3(self):
        matrix = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ]
        self.assertEqual(matrix_diagonal_sum(matrix), 15)

    def test_matrix_diagonal_sum_2x2(self):
        matrix = [
            [1, 2],
            [3, 4]
        ]
        self.assertEqual(matrix_diagonal_sum(matrix), 5)

    def test_matrix_diagonal_sum_1x1(self):
        matrix = [[10]]
        self.assertEqual(matrix_diagonal_sum(matrix), 10)

    def test_matrix_diagonal_sum_4x4(self):
        matrix = [
            [1, 0, 0, 0],
            [0, 2, 0, 0],
            [0, 0, 3, 0],
            [0, 0, 0, 4]
        ]
        self.assertEqual(matrix_diagonal_sum(matrix), 10)

    def test_matrix_diagonal_sum_empty(self):
        self.assertEqual(matrix_diagonal_sum([]), 0)


if __name__ == "__main__":
    unittest.main()
