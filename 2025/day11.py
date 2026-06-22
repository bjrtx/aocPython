from collections import defaultdict
from functools import cache

from aocd.models import Puzzle

puzzle = Puzzle(year=2025, day=11)
data = puzzle.input_data

successors = defaultdict(list)
for row in data.splitlines():
    start, *nodes = row.split()
    start = start[:-1]
    successors[start] = nodes

# The graph is a DAG. In particular, no path from "dac" to "fft" to avoid loops.


@cache
def paths(s, t):
    return sum(paths(c, t) for c in successors[s]) if s != t else 1


puzzle.answer_a = paths("you", "out")
puzzle.answer_b = paths("svr", "fft") * paths("fft", "dac") * paths("dac", "out")
