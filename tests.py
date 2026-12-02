"""
Тесты корректности реализаций алгоритмов Дейкстры и Беллмана-Форда.

run_cpp и run_fptl вызываются как run_*(fname, n_threads, algo, s, t) и
должны возвращать длину кратчайшего пути из вершины s в вершину t.
Результат каждой реализации сравнивается с эталонными реализациями из
reference.py, а также с ожидаемыми значениями, приведёнными ниже.

Ожидаемые значения:

1.txt
- s=0, t=14 -> d=20
- s=0, t=16 -> d=22
- s=1, t=13 -> d=17
- s=6, t=16 -> d=8
- s=2, t=8 -> d=14
- s=11, t=13 -> d=33
- s=14, t=0 -> d=20
- s=12, t=14 -> d=23

2.txt
- s=0, t=16 -> d=17
- s=0, t=13 -> d=14
- s=0, t=19 -> d=16
- s=2, t=14 -> d=12
- s=11, t=7 -> d=22
- s=10, t=13 -> d=21
- s=8, t=3 -> d=24
- s=13, t=14 -> d=37
"""

import pytest

from reference import dijkstra, bellman_ford
from utils import run_cpp, run_fptl

# Допустимая погрешность сравнения расстояний (они целочисленные).
ABS_TOL = 1e-6

# (файл с графом, s, t, ожидаемое расстояние) — из докстринга выше.
CASES = [
    ("data/1.txt", 0, 14, 20),
    ("data/1.txt", 0, 16, 22),
    ("data/1.txt", 1, 13, 17),
    ("data/1.txt", 6, 16, 8),
    ("data/1.txt", 2, 8, 14),
    ("data/1.txt", 11, 13, 33),
    ("data/1.txt", 14, 0, 20),
    ("data/1.txt", 12, 14, 23),
    ("data/2.txt", 0, 16, 17),
    ("data/2.txt", 0, 13, 14),
    ("data/2.txt", 0, 19, 16),
    ("data/2.txt", 2, 14, 12),
    ("data/2.txt", 11, 7, 22),
    ("data/2.txt", 10, 13, 21),
    ("data/2.txt", 8, 3, 24),
    ("data/2.txt", 13, 14, 37),
]

ALGORITHMS = ["dijkstra", "bellman_ford"]

# Проверяем и последовательный режим (1 поток), и параллельный (8 потоков).
THREADS = [1, 8]

# Эталонные реализации, с которыми сравниваются run_cpp и run_fptl.
REFERENCES = {
    "dijkstra": dijkstra,
    "bellman_ford": bellman_ford,
}


# Идентификаторы тестов вида "1-s0-t14" для читаемого вывода pytest.
CASE_IDS = [
    f"{fname.removeprefix('data/').removesuffix('.txt')}-s{s}-t{t}"
    for fname, s, t, _ in CASES
]


def _check_distance(run, fname, n_threads, algo, s, t, expected):
    """
    Проверяет один замер.
    """
    reference = REFERENCES[algo](fname, s, t)
    assert expected == pytest.approx(reference, abs=ABS_TOL), (
        f"Ожидаемое значение {expected} для {fname}, s={s}, t={t} не совпадает "
        f"с {algo} из reference.py ({reference})"
    )

    actual = run(fname, n_threads, algo, s, t)
    assert actual == pytest.approx(reference, abs=ABS_TOL), (
        f"{run.__name__}: {algo}, {fname}, s={s}, t={t}, "
        f"n_threads={n_threads}: получено {actual}, "
        f"эталон {reference}, ожидалось {expected}"
    )


class TestOpenMP:
    """Тесты реализации на C++/OpenMP (run_cpp)."""

    @pytest.mark.parametrize("fname, s, t, expected", CASES, ids=CASE_IDS)
    @pytest.mark.parametrize("algo", ALGORITHMS)
    @pytest.mark.parametrize("n_threads", THREADS, ids=lambda n: f"threads={n}")
    def test_distance(self, fname, n_threads, algo, s, t, expected):
        _check_distance(run_cpp, fname, n_threads, algo, s, t, expected)


class TestFPTL:
    """Тесты реализации на FPTL (run_fptl)."""

    @pytest.mark.parametrize("fname, s, t, expected", CASES, ids=CASE_IDS)
    @pytest.mark.parametrize("algo", ALGORITHMS)
    @pytest.mark.parametrize("n_threads", THREADS, ids=lambda n: f"threads={n}")
    def test_distance(self, fname, n_threads, algo, s, t, expected):
        _check_distance(run_fptl, fname, n_threads, algo, s, t, expected)
