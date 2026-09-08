import unittest
from solution import knights_tour


class TestKnightsTour(unittest.TestCase):

    def assert_valid_tour(self, n, starting_position):
        tour = knights_tour(n, starting_position)

        # The tour should begin at the requested position.
        self.assertEqual(tour[0], starting_position)

        # It should visit every square.
        self.assertEqual(len(tour), n * n)

        # No square should be visited twice.
        self.assertEqual(len(set(tour)), n * n)

        # Every coordinate should be on the board.
        for row, col in tour:
            self.assertTrue(0 <= row < n)
            self.assertTrue(0 <= col < n)

        # Every consecutive pair must be a legal knight move.
        for current, following in zip(tour, tour[1:]):
            row_difference = abs(current[0] - following[0])
            col_difference = abs(current[1] - following[1])

            self.assertIn(
                (row_difference, col_difference),
                {(1, 2), (2, 1)}
            )

    def test_5_by_5_tour(self):
        self.assert_valid_tour(5, (0, 0))

    def test_6_by_6_tour(self):
        self.assert_valid_tour(6, (0, 0))

    def test_different_starting_position(self):
        self.assert_valid_tour(6, (2, 3))

    def test_list_position_is_accepted(self):
        tour = knights_tour(6, [0, 0])
        self.assertEqual(tour[0], (0, 0))

    def test_board_too_small(self):
        with self.assertRaises(ValueError):
            knights_tour(4, (0, 0))

    def test_negative_row(self):
        with self.assertRaises(ValueError):
            knights_tour(6, (-1, 0))

    def test_column_outside_board(self):
        with self.assertRaises(ValueError):
            knights_tour(6, (0, 6))

    def test_position_is_not_indexable(self):
        with self.assertRaises(TypeError):
            knights_tour(6, None)

    def test_position_has_too_few_values(self):
        with self.assertRaises(TypeError):
            knights_tour(6, (0,))

    def test_position_has_too_many_values(self):
        with self.assertRaises(TypeError):
            knights_tour(6, (0, 0, 0))


if __name__ == "__main__":
    unittest.main()