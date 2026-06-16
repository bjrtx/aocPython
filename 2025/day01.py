from aocd.models import Puzzle

puzzle = Puzzle(year=2025, day=1)
data = puzzle.input_data.splitlines()


pos = 50
during = end = 0
for line in data:
    eps = 1 if line.startswith('R') else -1
    for step in range(int(line[1:])):
        pos = (pos + eps) % 100
        during += pos == 0
    end += pos == 0

puzzle.answer_a = end
puzzle.answer_b = during