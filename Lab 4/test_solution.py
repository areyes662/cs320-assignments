import unittest

from solution import longest_path


class TestLongestPath(unittest.TestCase):
    # Test longest_path with valid and invalid toruses

    def assert_valid_path(self, torus, trail):
        # Check that a returned trail follows all path rules
        row_count = len(torus)
        column_count = len(torus[0])

        self.assertIsInstance(trail, list)
        self.assertEqual(len(trail), len(set(trail)))

        for position in trail:
            self.assertIsInstance(position, tuple)
            self.assertEqual(len(position), 2)

            row, column = position
            self.assertGreaterEqual(row, 0)
            self.assertLess(row, row_count)
            self.assertGreaterEqual(column, 0)
            self.assertLess(column, column_count)

        for index in range(len(trail) - 1):
            row, column = trail[index]
            next_row, next_column = trail[index + 1]

            neighbors = {
                ((row - 1) % row_count, column),
                ((row + 1) % row_count, column),
                (row, (column - 1) % column_count),
                (row, (column + 1) % column_count),
            }

            self.assertIn((next_row, next_column), neighbors)
            self.assertLess(
                torus[row][column],
                torus[next_row][next_column],
            )

    def test_none_torus(self):
        # None should raise the required exception
        with self.assertRaisesRegex(ValueError, "^bad_torus$"):
            longest_path(None)

    def test_empty_torus(self):
        # An empty list should raise the required exception
        with self.assertRaisesRegex(ValueError, "^bad_torus$"):
            longest_path([])

    def test_torus_with_empty_row(self):
        # A torus with no columns should raise an exception
        with self.assertRaisesRegex(ValueError, "^bad_torus$"):
            longest_path([[]])

    def test_single_value(self):
        # A one-value torus has no path of length two
        self.assertEqual(longest_path([[8]]), [])

    def test_equal_values(self):
        # Equal values cannot form a strictly increasing path
        torus = [
            [4, 4],
            [4, 4],
        ]

        self.assertEqual(longest_path(torus), [])

    def test_two_values(self):
        # Two increasing adjacent values should form a path
        torus = [[1, 2]]
        trail = longest_path(torus)

        self.assert_valid_path(torus, trail)
        self.assertEqual(len(trail), 2)
        self.assertEqual(trail, [(0, 0), (0, 1)])

    def test_horizontal_wrapping(self):
        # A path should be able to wrap across the row boundary
        torus = [[2, 3, 4, 1]]
        trail = longest_path(torus)

        self.assert_valid_path(torus, trail)
        self.assertEqual(len(trail), 4)
        self.assertEqual(trail[0], (0, 3))
        self.assertEqual(trail[-1], (0, 2))

    def test_vertical_wrapping(self):
        # A path should be able to wrap across the column boundary
        torus = [
            [2],
            [3],
            [4],
            [1],
        ]
        trail = longest_path(torus)

        self.assert_valid_path(torus, trail)
        self.assertEqual(len(trail), 4)
        self.assertEqual(trail[0], (3, 0))
        self.assertEqual(trail[-1], (2, 0))

    def test_long_path(self):
        # The function should find a path containing every value
        torus = [
            [1, 2, 3],
            [6, 5, 4],
        ]
        trail = longest_path(torus)

        self.assert_valid_path(torus, trail)
        self.assertEqual(len(trail), 6)

        values = [
            torus[row][column]
            for row, column in trail
        ]
        self.assertEqual(values, [1, 2, 3, 4, 5, 6])

    def test_duplicate_values(self):
        # Duplicates should remain separate matrix positions
        torus = [
            [1, 2],
            [1, 2],
        ]
        trail = longest_path(torus)

        self.assert_valid_path(torus, trail)
        self.assertEqual(len(trail), 2)

    def test_negative_values(self):
        # Negative numbers should work like other numeric values
        torus = [
            [-4, -3],
            [-1, -2],
        ]
        trail = longest_path(torus)

        self.assert_valid_path(torus, trail)
        self.assertEqual(len(trail), 4)

    def test_original_torus_unchanged(self):
        # The function should not modify the provided matrix
        torus = [
            [3, 1],
            [4, 2],
        ]
        original = [row[:] for row in torus]

        longest_path(torus)

        self.assertEqual(torus, original)


if __name__ == "__main__":
    unittest.main()