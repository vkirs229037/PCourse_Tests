import pytest
from reference import dijkstra, bellman_ford

class TestClass:
    # мало ли...
    def test_sanity_check(self):
        g = "data/1.txt"
        for s, t, expected in [(0, 2, 9), (1, 3, 5), (4, 2, 1)]:
            d_d = dijkstra(g, s, t)
            assert d_d == expected
            d_bf = bellman_ford(g, s, t)
            assert d_bf == expected