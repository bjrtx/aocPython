from functools import cache
from math import prod

from aocd.models import Puzzle

puzzle = Puzzle(year=2015, day=24)
data = [int(l) for l in puzzle.input_data.splitlines()]
data.sort(reverse=True)

target_a = sum(data) // 3
target_b = sum(data) // 4

def sets(target, resources):
    if target == 0:
        yield ()
    elif not resources:
        return
    else:
        r, *rs = resources
        if r <= target:
            for t in sets(target - r, rs):
                yield r, *t
        yield from sets(target, rs)


def splittable(resources, n):
    if n == 1:
        yield tuple(resources)
    elif n == 2:
        yield from sets(sum(resources) // 2, resources)
    else:
        yield from (
            t
            for t in sets(sum(resources) // n, resources)
            if any(splittable(tuple({*resources} - {*t}), n - 1))
        )


puzzle.answer_a, puzzle.answer_b = (
    min((len(x), prod(x)) for x in splittable(data, k))[1]
    for k in (3, 4)
)
