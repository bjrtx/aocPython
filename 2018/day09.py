import re
from collections import deque
from itertools import cycle

from aocd.models import Puzzle

puzzle = Puzzle(year=2018, day=9)
data = puzzle.input_data

players, points = [
    int(x)
    for x in re.fullmatch(r"(\d+) players; last marble is worth (\d+) points", data).groups()]


def solve(marbles: int):
    necklace = deque([0])
    scores = [0 for _ in range(players)]
    for player, marble in zip(cycle(range(players)), range(1, marbles + 1)):
        if marble % 23:
            necklace.rotate(-2)
            necklace.appendleft(marble)
        else:
            necklace.rotate(7)
            scores[player] += marble + necklace.popleft()
    return max(scores)

puzzle.answer_a = solve(points)
puzzle.answer_b = solve(100 * points)