import numpy as np
import scipy
from aocd.models import Puzzle
from more_itertools.more import first, last


puzzle = Puzzle(year=2025, day=4)
data = (np.array([list(r) for r in puzzle.input_data.splitlines()]) == '@').astype(int)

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


puzzle.answer_a = str(np.count_nonzero(data - first(stages())))
puzzle.answer_b = str(np.count_nonzero(data - last(stages())))
