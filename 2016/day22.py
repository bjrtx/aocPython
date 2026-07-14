import re
from operator import itemgetter

from aocd.models import Puzzle

puzzle = Puzzle(year=2016, day=22)
data = puzzle.input_data

nodes = [
    tuple(int(x) for x in row)
    for row in re.findall(r'/dev/grid/node-x(\d+)-y(\d+)\W+(\d+)T\W+(\d+)T\W+(\d+)T\W+(\d+)%', data)]

by_dec_available = sorted(nodes, key=itemgetter(4), reverse=True)

res = 0
for node in sorted(nodes, key=itemgetter(3)):
    if node[3]:
        while by_dec_available and by_dec_available[-1][4] < node[3]:
            by_dec_available.pop()
        res += len(by_dec_available) - (node[3] <= node[4])

puzzle.answer_a = res
