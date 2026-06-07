import itertools

from aocd.models import Puzzle
from collections import Counter

puzzle = Puzzle(year=2025, day=2)
data = [
    range.split('-', maxsplit=1)
    for range in puzzle.input_data.split(',')]


def is_invalid(candidate, lo, hi, cond=False):
    return (lo <= candidate <= hi
            and (s := str(candidate))
            and any(s == s[:len(s) // i] * i for i in range(2, 3 if cond else (len(s) + 1))))


def invalid_ids(lo, hi, cond=True):
    return (n for n in range(lo, hi + 1) if is_invalid(n, lo, hi, cond))


puzzle.answer_a = sum(sum(invalid_ids(*map(int, bounds))) for bounds in data)
puzzle.answer_b = sum(sum(invalid_ids(*map(int, bounds), cond=False)) for bounds in data)