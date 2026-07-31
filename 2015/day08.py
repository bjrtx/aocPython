from aocd.models import Puzzle

puzzle = Puzzle(year=2015, day=8)
data = puzzle.input_data

literals = memory = representation_minus_literals = 0
for l in data.splitlines():
        literals += len(l)
        memory += len(eval(l))
        representation_minus_literals += + l.count('"') + l.count('\\') + 2

puzzle.answer_a = literals - memory
puzzle.answer_b = representation_minus_literals
