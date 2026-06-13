import collections
import graphlib
import itertools
import re
from operator import itemgetter
from functools import cache
from collections import defaultdict

import more_itertools
import numpy as np
from aocd.models import Puzzle


puzzle = Puzzle(year=2025, day=7)
data = puzzle.examples[0].input_data
data = puzzle.input_data

data = np.array([list(line) for line in data.splitlines()])
m, n = data.shape
splitters = np.argwhere(data == '^')


splitters_below = {}
left_nb = defaultdict(lambda: None)
right_nb = defaultdict(lambda: None)
start_pos = tuple(map(int, np.argwhere(data == 'S')[0]))
for p in itertools.chain(sorted(splitters, key=itemgetter(0), reverse=True),  (start_pos, )):
    r, c = map(int, p)
    p = (r, c)
    if c - 1 in splitters_below:
        left_nb[p] = splitters_below[c - 1]
    if c + 1 in splitters_below:
        right_nb[p] = splitters_below[c + 1]
    splitters_below[c] = p


@cache
def splits(t):
    if t:
        return 1 + splits(left_nb[t]) + splits(right_nb[t])
    else:
        return 0


@cache
def children(t):
    if t:
        return {t} | children(left_nb[t]) | children(right_nb[t])
    else:
        return set()


@cache
def timelines(t):
    if t:
        return timelines(left_nb[t]) + timelines(right_nb[t])
    else:
        return 1

puzzle.answer_a = len(children(start_pos))
puzzle.answer_b = timelines(start_pos)