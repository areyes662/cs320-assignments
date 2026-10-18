
import unittest
from solution import select_k_sorted


class TestSelectKSorted(unittest.TestCase):

    def test_first_smallest(self):
        numbers = [8, 3, 1, 9, 5]
        self.assertEqual(select_k_sorted(numbers, 1), 1)

    def test_last_largest(self):
        numbers = [8, 3, 1, 9, 5]
        self.assertEqual(select_k_sorted(numbers, 5), 9)

    def test_middle_value(self):
        numbers = [8, 3, 1, 9, 5]
        self.assertEqual(select_k_sorted(numbers, 3), 5)

    def test_unsorted_list(self):
        numbers = [12, 4, 19, 7, 2, 15]
        self.assertEqual(select_k_sorted(numbers, 4), 12)

    def test_sorted_list(self):
        numbers = [1, 2, 3, 4, 5]
        self.assertEqual(select_k_sorted(numbers, 3), 3)

    def test_reverse_sorted_list(self):
        numbers = [5, 4, 3, 2, 1]
        self.assertEqual(select_k_sorted(numbers, 3), 3)

    def test_duplicate_values(self):
        numbers = [4, 2, 4, 1, 2, 4]
        self.assertEqual(select_k_sorted(numbers, 4), 4)

    def test_all_same_values(self):
        numbers = [7, 7, 7, 7]
        self.assertEqual(select_k_sorted(numbers, 2), 7)

    def test_negative_numbers(self):
        numbers = [-5, 3, -10, 0, 8]
        self.assertEqual(select_k_sorted(numbers, 2), -5)

    def test_single_element(self):
        self.assertEqual(select_k_sorted([42], 1), 42)

    def test_tuple_input(self):
        numbers = (9, 1, 5, 3)
        self.assertEqual(select_k_sorted(numbers, 2), 3)

    def test_string_input(self):
        self.assertEqual(select_k_sorted("dbca", 2), "b")

    def test_range_input(self):
        numbers = range(10, 0, -1)
        self.assertEqual(select_k_sorted(numbers, 4), 4)

    def test_empty_list(self):
        with self.assertRaises(ValueError):
            select_k_sorted([], 1)

    def test_none_input(self):
        with self.assertRaises(ValueError):
            select_k_sorted(None, 1)

    def test_non_indexable_input(self):
        with self.assertRaises(ValueError):
            select_k_sorted(123, 1)

    def test_zero_k(self):
        with self.assertRaises(IndexError):
            select_k_sorted([1, 2, 3], 0)

    def test_negative_k(self):
        with self.assertRaises(IndexError):
            select_k_sorted([1, 2, 3], -2)

    def test_k_too_large(self):
        with self.assertRaises(IndexError):
            select_k_sorted([1, 2, 3], 4)

    def test_empty_input_before_invalid_k(self):
        with self.assertRaises(ValueError):
            select_k_sorted([], -2)

    def test_original_list_unchanged(self):
        numbers = [9, 2, 7, 4, 1]
        original = numbers.copy()

        select_k_sorted(numbers, 3)

        self.assertEqual(numbers, original)

    def test_multiple_k_values(self):
        numbers = [6, 1, 9, 3, 7, 2]

        for k in range(1, len(numbers) + 1):
            with self.subTest(k=k):
                self.assertEqual(
                    select_k_sorted(numbers, k),
                    sorted(numbers)[k - 1]
                )


if __name__ == "__main__":
    unittest.main()
