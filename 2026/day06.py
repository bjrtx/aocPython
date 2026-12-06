from collections import defaultdict
from itertools import product
import math

from aocd.models import Puzzle
from more_itertools import one
import numpy as np

puzzle = Puzzle(year=2026, day=6)
data = puzzle.input_data.splitlines()


neighb = defaultdict(set)
for line in data:
    node, neighbors = line.split('-')
    neighb[node].update(neighbors := neighbors.split(','))

    for other in neighbors:
        neighb[other].add(node)

n = math.isqrt(len(neighb))
rows = np.empty((n, n), dtype=object)
remaining = set(neighb)

for row in range(n):
    for col in range(n):
        selected =  next(
            c 
            for c in (
                (neighb[rows[row - 1, col]] if row else remaining) 
                & (neighb[rows[row, col - 1]] if col else remaining)
                & remaining)
            if len(neighb[c] & remaining) == (row < n - 1) + (col < n - 1)
        )
        rows[row, col] = selected
        remaining.remove(selected)

puzzle.answer_a = rows[n // 2, n // 2]  # type: ignore


def is_compatible(view):
    diff = one(np.argwhere(view == '1')) - [47, 30]
    dx, dy = diff
    return (
        0 <= 29 + dx < n
        and 0 <= 59 + dy < n
        and 0 <= 56 + dx < n
        and 0 <= 35 + dy < n
        and view[29 + dx, 59 + dy] == '2'
        and view[56 + dx, 35 + dy] == '3'
    )

view = rows
for i, j in product(range(4), range(2)):
    view = np.rot90(rows, k=i)
    if j: 
        view = view.T
    if is_compatible(view):
        break

ans = one(np.argwhere(view == '2026')) - one(np.argwhere(view == '1')) + [47, 30]
puzzle.answer_b = f'{ans[0]},{ans[1]}'
