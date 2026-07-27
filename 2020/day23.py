from itertools import pairwise

import more_itertools
from aocd.models import Puzzle
from more_itertools import iterate, take

puzzle = Puzzle(year=2020, day=23)
data = puzzle.input_data


def run(moves, max_cups):
    cups = [int(c) for c in data] + list(range(10, max_cups + 1))
    succ = [0 for _ in cups + [()]]
    for a, b in pairwise(cups):
        succ[a] = b
    succ[cups[-1]] = cups[0]

    current = cups[0]
    for _ in range(moves):
        _, a, b, c = take(4, iterate(succ.__getitem__, current))
        destination = (current - 1) or max_cups
        while destination in (a, b, c):
            destination -= 1
            if destination == 0:
                destination = max_cups
        succ[current], succ[destination], succ[c] = succ[c], a, succ[destination]
        current = succ[current]
    return succ

succ = run(100, 9)
puzzle.answer_a = int(''.join([
    str(x) for x in more_itertools.take(8, more_itertools.iterate(succ.__getitem__, succ[1]))]))

succ = run(10_000_000, 1_000_000)
puzzle.answer_b = succ[1] * succ[succ[1]]
