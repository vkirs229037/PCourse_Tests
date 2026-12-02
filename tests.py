import pytest
from utils import read_graph
from reference import dijkstra, bellman_ford

class TestClass:
    def test_1(self):
        g, _ = read_graph("data/1.txt")
        for s, t, expected in [(0, 2, 9), (1, 3, 5), (4, 2, 1)]:
            d_d = dijkstra(g, s, t)
            assert d_d == expected
            d_bf = bellman_ford(g, s, t)
            assert d_bf == expected