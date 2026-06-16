from heapq import nlargest
from itertools import combinations
from math import hypot, prod

import networkx as nx
from aocd.models import Puzzle
from more_itertools import take

puzzle = Puzzle(year=2025, day=8)
data = puzzle.input_data

points = [eval(l) for l in data.splitlines()]

pairs = sorted(
    combinations(points, 2),
    key=lambda p: hypot(p[0][0] - p[1][0], p[0][1] - p[1][1], p[0][2] - p[1][2]))


g = nx.Graph()
g.add_nodes_from(points)
g.add_edges_from(take(1000, pairs))

puzzle.answer_a = prod(nlargest(3, (len(c) for c in nx.connected_components(g))))

for (x, y) in pairs:
    g.add_edge(x, y)
    if nx.is_connected(g):
        break
else:
    raise ValueError("No solution found")

puzzle.answer_b = x[0] * y[0]
