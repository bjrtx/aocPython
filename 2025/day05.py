from math import ceil, floor

import intervaltree
from aocd.models import Puzzle


puzzle = Puzzle(year=2025, day=5)
data = puzzle.input_data

fresh, queries = data.split('\n\n')
ranges = [(int((x := line.split('-'))[0]) - 0.6, int(x[1]) + 0.6) for line in fresh.splitlines()]

tree = intervaltree.IntervalTree.from_tuples(ranges)
tree.merge_overlaps()

puzzle.answer_a = sum(tree.overlaps_point(int(q)) for q in queries.splitlines())
puzzle.answer_b = sum(floor(i.end) - ceil(i.begin) + 1 for i in tree.items())