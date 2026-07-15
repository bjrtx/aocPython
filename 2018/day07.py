import re
from itertools import count

import networkx as nx
from aocd.models import Puzzle

puzzle = Puzzle(year=2018, day=7)
data = puzzle.input_data

g = nx.DiGraph()
g.add_edges_from(re.findall(r"Step ([A-Z]+) must be finished before step ([A-Z]+) can begin.", data))

puzzle.answer_a = ''.join(nx.lexicographical_topological_sort(g))

ongoing = {}
for t in count():
    newly_completed = [task for task, time in ongoing.items() if time == 1]
    g.remove_nodes_from(newly_completed)
    if not g.order():
        break
    ongoing = {
        task: time - 1
        for task, time in ongoing.items()
        if time > 1
    }
    if len(ongoing) < 5:
        available = [n for n in g.nodes() if g.in_degree(n) == 0 and n not in ongoing]
        available.sort(reverse=True)
        while len(ongoing) < 5 and available:
            task = available.pop()
            ongoing[task] = ord(task) - ord('A') + 61

puzzle.answer_b = t