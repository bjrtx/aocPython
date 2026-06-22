import itertools
import math
import operator
from functools import reduce

import numpy as np
from scipy.optimize import linprog
from aocd.models import Puzzle

puzzle = Puzzle(year=2025, day=10)
data = puzzle.input_data

res = 0
for line in data.splitlines():
    goal, *resources, _ = line.split()
    goal = sum(1 << i for i, c in enumerate(goal[1:-1]) if c == '#')
    resources = [sum(1 << k for k in eval(t.replace(')', ',)'))) for t in resources]
    res += next(
        k
        for k in itertools.count(1)
        for comb in itertools.combinations(resources, k)
        if reduce(operator.xor, comb) == goal)

puzzle.answer_a = res

res = 0
for line in data.splitlines():
    _, *resources, goal = line.split()
    goal = np.array(eval(goal[1:-1]), dtype=int)
    A_eq = np.zeros((len(goal), len(resources)), dtype=int)
    for j, r in enumerate(resources):
        for i  in eval(r.replace(')', ',)')):
            A_eq[i, j] = 1
    res += math.floor(linprog(
        c = np.ones(len(resources), dtype=int),
        A_eq = A_eq,
        b_eq = goal,
        method="highs",
        integrality=1
    ).fun)

puzzle.answer_b = res