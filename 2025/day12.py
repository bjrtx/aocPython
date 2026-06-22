from functools import cache
from math import prod

import numpy as np
from aocd.models import Puzzle

puzzle = Puzzle(year=2025, day=12)
data = puzzle.input_data


*shapes, regions = data.split("\n\n")
shapes = [np.array([list(r) for r in s.lstrip("0123456789:").split()]) == '#' for s in shapes]

def quick_check(shape, constraints: tuple[int]):
    if 9 * sum(constraints) <= prod(shape):
        return True
    elif sum(k * np.sum(shapes[i]) for i, k in enumerate(constraints)) > prod(shape):
        return False
    else:
        return None

@cache
def is_feasible(shape, constraints: tuple[int], set_pieces=tuple()):
    if (check := quick_check(shape, constraints)) is not None:
        return check

    frame = np.zeros(shape, dtype=int)
    for x, y, p, rot in set_pieces:
        if x + 3 <= shape[0] and y + 3 <= shape[1]:
            frame[x: x + 3, y: y + 3] += np.rot90(shapes[p], rot)
            if (frame[x : x + 3, y : y + 3] > 1).any():
                return False
        else:
            return False

    return next(
        (any(
            is_feasible(shape, constraints[:p] + (constraints[p] - 1,) + constraints[p + 1:], set_pieces + ((i, j, p, rot),))
                for i in range(shape[0])
                for j in range(shape[1])
                for rot in range(4))
        for p, x in enumerate(constraints) if x),
        True)


puzzle.answer_a = sum(
    is_feasible(shape, constraints)
    for shape, constraints in ((tuple(int(d) for d in s.split('x', 1)), tuple(int(d) for d in c.split()))
    for s, c in (row.split(": ", 1) for row in regions.splitlines())))
