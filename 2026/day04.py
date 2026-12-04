from aocd.models import Puzzle
from more_itertools import grouper

puzzle = Puzzle(year=2026, day=4)
data = puzzle.input_data.splitlines()

def cost(word):
   return next(
        i
        for i in range(1, len(word) + 1)
        if all(
            len(set(t) - {'?'}) <= 1 
            for t in zip(*grouper(word, i, incomplete='fill', fillvalue='?'))
        )
   )

   
puzzle.answer_a = sum(cost(line) for line in data) # type: ignore
puzzle.answer_b = cost(''.join(data)) # type: ignore