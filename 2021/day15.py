import networkx as nx
from aocd.models import Puzzle

puzzle = Puzzle(year=2021, day=15)
data = puzzle.input_data


g = nx.DiGraph()
h = nx.DiGraph()
m = len(data.splitlines())
n = len(data.splitlines()[0])


for (i, row) in enumerate(data.splitlines()):
    for (j, col) in enumerate(row):
        for c in range(5):
            for r in range(5):
                h.add_node((c * m + i, r * n + j), cost=(int(col) + r + c - 1) % 9 + 1)


for i in range(m):
    for j in range(n):
        for c in range(5):
            for r in range(5):
                x, y = (c * m + i, r * n + j)
                for nb in ((x - 1, y), (x + 1, y), (x, y + 1), (x, y - 1)):
                    if 0 <= nb[0] < 5 * m and 0 <= nb[1] < 5 * n:
                        h.add_edge(nb, (x, y), weight=h.nodes[x, y]['cost'])

g = h.subgraph((i, j) for i in range(m) for j in range(n))

puzzle.answer_a = nx.dijkstra_path_length(g, (0, 0), (m - 1, n - 1))
puzzle.answer_b = nx.dijkstra_path_length(h, (0, 0), (5 * m - 1, 5 * n - 1))