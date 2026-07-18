from itertools import product

from aocd.models import Puzzle

puzzle = Puzzle(year=2020, day=17)
initial = {
    (x, y, 0, 0)
    for x, row in enumerate(puzzle.input_data.splitlines())
    for y, c in enumerate(row)
    if c == '#'}

def neighbours(t, fourth_dim=False):
    x, y, z, w = t
    return {
        (x + dx, y + dy, z + dz, w + dw)
        for dx, dy, dz in product(range(-1, 2), repeat=3)
        for dw in (range(-1, 2) if fourth_dim else (0,))
        if any((dx, dy, dz, dw))
    }

def active_cubes(fourth_dim=False):
    active = set(initial)
    for _ in range(6):
        boundary = {
            x
            for t in active
            for x in neighbours(t, fourth_dim)
        }
        active = {
            cube
            for cube in active
            if 2 <= len(neighbours(cube, fourth_dim) & active) <= 3
        } | {
            cube
            for cube in boundary - active
            if len(neighbours(cube, fourth_dim) & active) == 3
        }
    return len(active)

puzzle.answer_a, puzzle.answer_b = active_cubes(), active_cubes(fourth_dim=True)
