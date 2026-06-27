import itertools
from operator import itemgetter

import shapely
from aocd.models import Puzzle


puzzle = Puzzle(year=2025, day=9)
data = puzzle.input_data

points = [eval(l) for l in data.splitlines()]
loop = shapely.polygons(points)

puzzle.answer_a = max((abs(a - c) + 1) * (abs(b - d) + 1) for (a, b), (c, d) in itertools.product(points, points))

puzzle.answer_b = next(r
                       for r, (a, b), (c, d) in sorted(
    (((abs(p[0] - q[0]) + 1) * (abs(p[1] - q[1]) + 1), p, q)
    for p, q in itertools.product(points, points)),
    key = itemgetter(0),
    reverse = True)
    if shapely.linearrings([[a, b], [c, b], [c, d], [a, d]]).covered_by(loop))
