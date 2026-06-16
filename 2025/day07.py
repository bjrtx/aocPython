from collections import defaultdict
from functools import cache
from itertools import chain
from operator import itemgetter

import numpy as np
from aocd.models import Puzzle

puzzle = Puzzle(year=2025, day=7)
data = puzzle.input_data

data = np.array([list(line) for line in data.splitlines()])
splitters = np.argwhere(data == '^')


splitters_below: defaultdict[int, tuple[int, int] | None] = defaultdict(lambda: None)
left_nb = defaultdict(lambda: None)
right_nb = defaultdict(lambda: None)
start_pos = tuple(map(int, np.argwhere(data == 'S')[0]))

for r, c in chain(sorted(splitters, key=itemgetter(0), reverse=True),  (start_pos, )):
    r, c = int(r), int(c)
    left_nb[(r, c)] = splitters_below[c - 1]
    right_nb[(r, c)] = splitters_below[c + 1]
    splitters_below[c] = (r, c)


@cache
def children(t):
    return {t} | children(left_nb[t]) | children(right_nb[t]) if t else set()


@cache
def timelines(t):
    return timelines(left_nb[t]) + timelines(right_nb[t]) if t else 1


puzzle.answer_a = len(children(start_pos))
puzzle.answer_b = timelines(start_pos)