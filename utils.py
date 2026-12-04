"""
Вспомогательные функции.
"""
from typing import Literal
import os
import sys
import subprocess as sp
import re

type Algo = Literal["dijkstra"] | Literal["bellman_ford"]

if os.name == "nt":
    CPP = os.environ.get(
        "CPP_EXE", os.path.join("..", "Course_OpenMP", "build", "course.exe"))
    FPTL = [sys.executable,
            os.path.join("..", "Course_FPTL", "course_fptl.py")]
else:
    CPP = os.environ.get("CPP_EXE", "../Course_OpenMP/build/course")
    FPTL = ["../Course_FPTL/course_fptl"]


def run_cpp(fname: str, n_threads: int, algo: Algo, s: int, t: int) -> float:
    result = sp.run([CPP, algo, fname, str(n_threads), str(s), str(t)], capture_output=True, text=True, errors="replace")
    if result.returncode != 0:
        raise RuntimeError(f"Ошибка CPP:\n{result.stdout}\n{result.stderr}")
    lines = [line for line in result.stdout.splitlines() if line.strip()]
    return float(lines[1])


def run_fptl(fname: str, n_threads: int, algo: Algo, s: int, t: int) -> float:
    result = sp.run([*FPTL, algo, fname, str(n_threads), str(s), str(t)], capture_output=True, text=True, errors="replace")
    if result.returncode != 0:
        raise RuntimeError(f"Ошибка FPTL:\n{result.stdout}\n{result.stderr}")
    lines = [line for line in result.stdout.splitlines() if line.strip()]
    return float(lines[1])