import more_itertools
import numpy as np

from aocd.models import Puzzle

puzzle = Puzzle(year=2025, day=6)
data = puzzle.input_data

puzzle.answer_a = sum(
    eval(op.join(values))
    for *values, op in np.array([row.split() for row in data.splitlines()]).T)

columns = map(''.join, np.array([list(row) for row in data.splitlines()]).T[::-1])
puzzle.answer_b = sum(
    eval(last[-1].join(cols + [last[:-1]]))
    for *cols, last in more_itertools.split_at(columns, lambda col: all(x == ' ' for x in col))
)
