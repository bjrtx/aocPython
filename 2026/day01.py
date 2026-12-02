from heapq import nlargest, nsmallest
from math import prod
from collections import Counter

from aocd.models import Puzzle

puzzle = Puzzle(year=2026, day=1)
data = puzzle.input_data.splitlines()

counts = [(v, k) for k, v in Counter(data).items()]

puzzle.answer_a = prod(int(x) for _, x in nlargest(3, counts)) # type: ignore
puzzle.answer_b = prod(int(x) for _, x in nsmallest(3, counts)) # type: ignore