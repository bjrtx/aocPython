from math import ceil, floor

import intervaltree


import more_itertools
from aocd.models import Puzzle
from intervaltree import Interval

puzzle = Puzzle(year=2025, day=5)
data = puzzle.examples[0].input_data
data = puzzle.input_data

fresh, queries = data.split('\n\n')
ranges = [(int((x := line.split('-'))[0]) - 0.6, int(x[1]) + 0.6) for line in fresh.splitlines()]
print(ranges)

tree = intervaltree.IntervalTree.from_tuples(ranges)
tree.merge_overlaps()

queries = (int(q) for q in queries.splitlines())

print(tree)
puzzle.answer_a = sum(tree.overlaps_point(q) for q in queries)
puzzle.answer_b = sum(floor(i.end) - ceil(i.begin) + 1 for i in tree.items())