import re

from aocd.models import Puzzle

puzzle = Puzzle(year=2020, day=24)
data = puzzle.input_data


black = set()
for line in data.splitlines():
    tot = len(line)
    a = r = c = 0
    for m in re.finditer(r"(se|sw|nw|w|ne|e)", line):
        tot -= len(m.group())
        match m.group():
            case "e":
                c += 1
            case "se":
                r += a
                c += a
                a = 1 - a
            case "sw":
                r += a
                a = 1 - a
                c -= a
            case "nw":
                a = 1 - a
                r -= a
                c -= a
            case "w":
                c -= 1
            case "ne":
                c += a
                a = 1 - a
                r -= a
    black ^= {(a, r, c)}


puzzle.answer_a = len(black)


def neighbours(tile):
    a, r, c = tile
    na = 1 - a
    return {(na, r - na, c - na), (na, r - na, c + a), (a, r, c - 1),
            (a, r, c + 1), (na, r + a, c - na), (na, r + a, c + a)}

for _ in range(100):
    black_kept = {
        tile
        for tile in black
        if len(neighbours(tile) & black) in (1, 2)
    }
    white_to_black = {
        tile
        for b in black
        for tile in neighbours(b)
        if tile not in black and len(neighbours(tile) & black) == 2
    }
    black = black_kept | white_to_black


puzzle.answer_b = len(black)