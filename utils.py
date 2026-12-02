"""
Вспомогательные функции.
"""
from typing import Literal
import subprocess as sp
import re

type Algo = Literal["dijkstra"] | Literal["bellman_ford"]
CPP = "../Course_OpenMP/build/course"
FPTL = "../Course_FPTL/course_fptl"

def run_cpp(fname: str, n_threads: int, algo: Algo, s: int, t: int) -> float:
    result = sp.run([CPP, algo, fname, str(n_threads), str(s), str(t)], capture_output=True, text=True, errors="replace")
    if result.returncode != 0:
        raise RuntimeError(f"Ошибка CPP:\n{result.output}")
    lines = [line for line in result.stdout.splitlines() if line.strip()]
    return float(lines[1])

def run_fptl(fname: str, n_threads: int, algo: Algo, s: int, t: int) -> float:
    result = sp.run([FPTL, algo, fname, str(n_threads), str(s), str(t)], capture_output=True, text=True, errors="replace")
    if result.returncode != 0:
        raise RuntimeError(f"Ошибка FPTL:\n{result.output}")
    lines = [line for line in result.stdout.splitlines() if line.strip()]
    return float(lines[1])