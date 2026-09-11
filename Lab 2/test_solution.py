import unittest

from solution import (
    extract,
    insert,
    path,
)
from binary_tree_weighted import BinaryTreeWeighted
from solution import extract, insert, path


class TestMinHeap(unittest.TestCase):

    def setUp(self):
        self.heap = BinaryTreeWeighted()

    def check_heap_order(self, node):
        if node is None:
            return

        if node.left is not None:
            self.assertLessEqual(node.value, node.left.value)
            self.assertIs(node.left.parent, node)
            self.check_heap_order(node.left)

        if node.right is not None:
            self.assertLessEqual(node.value, node.right.value)
            self.assertIs(node.right.parent, node)
            self.check_heap_order(node.right)

    def check_weights(self, node):
        if node is None:
            return 0

        left_size = self.check_weights(node.left)
        right_size = self.check_weights(node.right)
        expected_weight = 1 + left_size + right_size

        self.assertEqual(node.weight, expected_weight)

        return expected_weight

    def check_complete_tree(self):
        if self.heap.is_empty():
            return

        queue = [self.heap]
        found_empty_position = False

        while queue:
            node = queue.pop(0)

            if node is None:
                found_empty_position = True
            else:
                self.assertFalse(
                    found_empty_position,
                    "A node appeared after an empty position"
                )

                queue.append(node.left)
                queue.append(node.right)

    def check_heap(self):
        if not self.heap.is_empty():
            self.check_heap_order(self.heap)
            self.check_weights(self.heap)
            self.check_complete_tree()

    def test_insert_into_empty_heap(self):
        insert(self.heap, 10)

        self.assertEqual(self.heap.value, 10)
        self.assertEqual(self.heap.weight, 1)
        self.assertFalse(self.heap.is_empty())

    def test_smallest_value_moves_to_root(self):
        insert(self.heap, 10)
        insert(self.heap, 7)
        insert(self.heap, 3)

        self.assertEqual(self.heap.value, 3)
        self.check_heap()

    def test_multiple_insertions(self):
        values = [8, 3, 10, 1, 6, 14, 4, 7]

        for value in values:
            insert(self.heap, value)
            self.check_heap()

        self.assertEqual(self.heap.weight, len(values))
        self.assertEqual(self.heap.value, min(values))

    def test_extract_returns_minimum(self):
        for value in [8, 3, 10, 1, 6]:
            insert(self.heap, value)

        removed = extract(self.heap)

        self.assertEqual(removed, 1)
        self.assertEqual(self.heap.value, 3)
        self.assertEqual(self.heap.weight, 4)
        self.check_heap()

    def test_all_values_extract_in_order(self):
        values = [8, 3, 10, 1, 6, 14, 4, 7]
        extracted_values = []

        for value in values:
            insert(self.heap, value)

        while not self.heap.is_empty():
            extracted_values.append(extract(self.heap))

            if not self.heap.is_empty():
                self.check_heap()

        self.assertEqual(extracted_values, sorted(values))

    def test_duplicate_values(self):
        values = [5, 2, 5, 2, 8, 2]
        extracted_values = []

        for value in values:
            insert(self.heap, value)

        while not self.heap.is_empty():
            extracted_values.append(extract(self.heap))

        self.assertEqual(extracted_values, [2, 2, 2, 5, 5, 8])

    def test_extract_only_value(self):
        insert(self.heap, 25)

        removed = extract(self.heap)

        self.assertEqual(removed, 25)
        self.assertTrue(self.heap.is_empty())

    def test_extract_empty_heap(self):
        with self.assertRaises(IndexError):
            extract(self.heap)

    def test_path_function(self):
        for value in [1, 2, 3, 4, 5, 6, 7]:
            insert(self.heap, value)

        root_path = path(self.heap, 1)
        left_child_path = path(self.heap, 2)
        left_grandchild_path = path(self.heap, 4)

        self.assertIs(root_path[-1], self.heap)
        self.assertIs(left_child_path[-1], self.heap.left)
        self.assertIs(left_grandchild_path[-1], self.heap.left.left)


if __name__ == "__main__":
    unittest.main()