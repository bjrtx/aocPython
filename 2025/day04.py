import itertools

from aocd.models import Puzzle
import numpy as np
import scipy
from more_itertools.more import first, last

puzzle = Puzzle(year=2025, day=4)
data = puzzle.examples[0].input_data.splitlines()
data = puzzle.input_data.splitlines()
data = (np.array([list(row) for row in data]) == '@').astype(int)
m, n = data.shape

k = np.ones((3, 3), dtype=int)

def stages():
    d = data
    while True:
        g = scipy.signal.convolve(d, k, mode='same') > 4
        new_d = d & g
        if (d == new_d).all():
            break
        else:
            d = new_d
            yield d

puzzle.answer_a = np.count_nonzero(data - first(stages()))
puzzle.answer_b = np.count_nonzero(data - last(stages()))
