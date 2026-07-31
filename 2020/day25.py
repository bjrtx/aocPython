from more_itertools import iter_index, iterate, nth
from aocd.models import Puzzle

puzzle = Puzzle(year=2020, day=25)
keys = [int(x) for x in puzzle.input_data.splitlines()]

def iterates(subject):
    return iterate(lambda x: x * subject % 20201227, start=1)


puzzle.answer_a = nth(
    iterates(keys[0]),
    next(iter_index(iterates(7), keys[1])))
