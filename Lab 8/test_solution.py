
import unittest

from solution import bellman_ford
from edgegraph2 import GraphEL, VertexEL, EdgeEL


class TestBellmanFord(unittest.TestCase):

    def setUp(self):
        self.graph = GraphEL()

        self.a = VertexEL("A")
        self.b = VertexEL("B")
        self.c = VertexEL("C")
        self.d = VertexEL("D")

        self.graph.add_vertex(self.a)
        self.graph.add_vertex(self.b)
        self.graph.add_vertex(self.c)
        self.graph.add_vertex(self.d)

    def add_edge(self, name, first, second, weight):
        edge = EdgeEL(name, first, second)
        edge.set_value(weight)
        self.graph.add_edge(edge)
        return edge

    def test_round_trip(self):
        ab = self.add_edge("AB", self.a, self.b, 2)
        bc = self.add_edge("BC", self.b, self.c, 3)
        cd = self.add_edge("CD", self.c, self.d, 2)
        da = self.add_edge("DA", self.d, self.a, 4)

        outward, homeward = bellman_ford(
            self.graph, self.a, self.c
        )

        self.assertEqual(outward, [ab, bc])
        self.assertEqual(homeward, [cd, da])

    def test_no_return_path(self):
        ab = self.add_edge("AB", self.a, self.b, 2)
        bc = self.add_edge("BC", self.b, self.c, 3)

        outward, homeward = bellman_ford(
            self.graph, self.a, self.c
        )

        self.assertEqual(outward, [ab, bc])
        self.assertIsNone(homeward)

    def test_same_vertex(self):
        with self.assertRaises(ValueError):
            bellman_ford(self.graph, self.a, self.a)

    def test_invalid_argument(self):
        with self.assertRaises(ValueError):
            bellman_ford(None, self.a, self.b)

        with self.assertRaises(ValueError):
            bellman_ford(self.graph, None, self.b)

    def test_missing_vertex(self):
        missing = VertexEL("Z")

        with self.assertRaises(ValueError):
            bellman_ford(self.graph, self.a, missing)

    def test_negative_weight(self):
        self.add_edge("AB", self.a, self.b, -2)

        with self.assertRaises(ValueError):
            bellman_ford(self.graph, self.a, self.b)

    def test_zero_weight(self):
        self.add_edge("AB", self.a, self.b, 0)

        with self.assertRaises(ValueError):
            bellman_ford(self.graph, self.a, self.b)

    def test_parallel_edges(self):
        slow = self.add_edge("slow", self.a, self.b, 10)
        fast = self.add_edge("fast", self.a, self.b, 2)

        outward, homeward = bellman_ford(
            self.graph, self.a, self.b
        )

        self.assertEqual(outward, [fast])
        self.assertEqual(homeward, [slow])


if __name__ == "__main__":
    unittest.main()
