"""
Вспомогательные функции.
"""
from typing import Literal

type Algo = Literal["dijkstra"] | Literal["bellman_ford"]

def run_cpp(fname: str, n_threads: int, s: int, t: int, algo: Algo) -> float:
    pass

def run_fptl(fname: str, n_threads: int, s: int, t: int, algo: Algo) -> float:
    pass