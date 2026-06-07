import re
from functools import cache

from aocd.models import Puzzle

puzzle = Puzzle(year=2025, day=3)
data = puzzle.input_data.splitlines()


@cache
def max_joltages(line, drop):
    if drop == 0:
        return int(line)
    elif drop == len(line) - 1:
        return int(max(*line))
    else:
        return max(int(line[0] + str(max_joltages(line[1:], drop))), max_joltages(line[1:], drop - 1))


puzzle.answer_a = sum(max_joltages(line, len(line) - 2) for line in data)
puzzle.answer_b = sum(max_joltages(line, len(line) - 12) for line in data)
