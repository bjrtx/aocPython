from collections import Counter
from itertools import chain, pairwise, repeat

from aocd.models import Puzzle

puzzle = Puzzle(year=2026, day=2)
data = puzzle.input_data

d = {k: i for i, k in enumerate("roygbv")}

def travel(program):
    def distance(i, j):
        return j - i if j > i else j - i + 6

    return sum(distance(d[a], d[b]) for a, b in pairwise(chain('r', program)))

puzzle.answer_a = travel(data) # type: ignore

counts = Counter(data)
puzzle.answer_b = travel(
    chain.from_iterable(repeat(k, counts[k]) for k in "rvbgyo")) # type: ignore