from collections import Counter
from itertools import chain, combinations, pairwise, permutations, repeat

from aocd.models import Puzzle
import numpy as np

puzzle = Puzzle(year=2026, day=3)
data = np.array(
    [list(l) for l in puzzle.input_data.splitlines()], dtype=str)   

corners = {tuple(pos) for pos in np.argwhere(data == "#")}
puzzle.answer_a = sum(
    (ai, bj) in corners and
    (bi, aj) in corners
    for (ai, aj), (bi, bj) in combinations(corners, 2)
    if ai - bi == aj - bj
) #type: ignore
puzzle.answer_b = sum(
    (ai + bj - aj, aj + ai - bi) in corners and
    (bi + bj - aj, bj + ai - bi) in corners
    for (ai, aj), (bi, bj) in permutations(corners, 2)
) // 4 # type: ignore

