import unittest

from solution import extract, insert, move_down, move_up


class TestMaxHeap(unittest.TestCase):

    def assert_max_heap(self, heap):
        # Check that every parent is at least as large as its children.
        for parent in range(len(heap)):
            left = (2 * parent) + 1
            right = (2 * parent) + 2

            if left < len(heap):
                self.assertGreaterEqual(heap[parent], heap[left])

            if right < len(heap):
                self.assertGreaterEqual(heap[parent], heap[right])

    def test_move_up(self):
        heap = [10, 7, 8, 12]

        move_up(heap, 3)

        self.assertEqual(heap[0], 12)
        self.assert_max_heap(heap)

    def test_insert_one_value(self):
        heap = []

        insert(heap, 10)

        self.assertEqual(heap, [10])

    def test_insert_multiple_values(self):
        heap = []

        for value in [4, 9, 2, 12, 7]:
            insert(heap, value)
            self.assert_max_heap(heap)

        self.assertEqual(heap[0], 12)
        self.assertEqual(len(heap), 5)

    def test_move_down(self):
        heap = [2, 9, 7, 4, 6]

        move_down(heap, 0)

        self.assertEqual(heap[0], 9)
        self.assert_max_heap(heap)

    def test_extract_maximum(self):
        heap = []

        for value in [4, 9, 2, 12, 7]:
            insert(heap, value)

        maximum = extract(heap)

        self.assertEqual(maximum, 12)
        self.assertEqual(len(heap), 4)
        self.assert_max_heap(heap)

    def test_extract_all_values(self):
        heap = []

        for value in [4, 9, 2, 12, 7]:
            insert(heap, value)

        removed = []

        while heap:
            removed.append(extract(heap))
            self.assert_max_heap(heap)

        self.assertEqual(removed, [12, 9, 7, 4, 2])

    def test_duplicate_values(self):
        heap = []

        for value in [5, 8, 5, 8, 3]:
            insert(heap, value)

        removed = []

        while heap:
            removed.append(extract(heap))

        self.assertEqual(removed, [8, 8, 5, 5, 3])

    def test_float_values(self):
        heap = []

        for value in [2.5, 7.1, 3.8, 1.2]:
            insert(heap, value)

        self.assertEqual(extract(heap), 7.1)
        self.assert_max_heap(heap)

    def test_string_values(self):
        heap = []

        for value in ["dog", "apple", "zebra", "cat"]:
            insert(heap, value)

        self.assertEqual(extract(heap), "zebra")
        self.assert_max_heap(heap)

    def test_insert_none(self):
        with self.assertRaisesRegex(ValueError, "null_key"):
            insert([], None)

    def test_extract_empty_heap(self):
        with self.assertRaisesRegex(ValueError, "empty_heap"):
            extract([])

    def test_incomparable_value(self):
        heap = []
        insert(heap, 10)

        with self.assertRaisesRegex(Exception, "heap_error"):
            insert(heap, "ten")

        self.assertEqual(heap, [10])

    def test_original_values_are_preserved(self):
        values = [6, 1, 10, 3, 8]
        heap = []

        for value in values:
            insert(heap, value)

        removed = []

        while heap:
            removed.append(extract(heap))

        self.assertEqual(sorted(removed), sorted(values))


if __name__ == "__main__":
    unittest.main()