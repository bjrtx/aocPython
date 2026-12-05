from functools import cache
from itertools import count
import re

from aocd.models import Puzzle
from more_itertools import duplicates_justseen

puzzle = Puzzle(year=2026, day=5)
data = puzzle.input_data.split()


def reachable(state):
    yield state

    for button in data:
        if m := re.fullmatch(r"\[(\d)\]", button):
            yield state * 10 + int(m[1])  
        elif m := re.fullmatch(r"\[\*(\d)\]", button):
            yield state * int(m[1])
        elif m := re.fullmatch(r"\[\/(\d)\]", button):
            yield state // int(m[1])
        elif m := re.fullmatch(r"\[(\d)->(\d)\]", button):
            yield int(str(state).replace(m[1], m[2]))
        elif button == '[oct]':
            yield int(oct(state)[2:])
        elif button == '[bksp]':
            yield state // 10


@cache        
def all_reachable(key_presses):
    if key_presses == 0:
        return frozenset({0})
    else:
        return frozenset(
            t 
            for s in all_reachable(key_presses - 1)
            for t in reachable(s)
            if t < 10_000
        )


puzzle.answer_a = sum(all_reachable(3)) # type: ignore
puzzle.answer_b = sum(next(duplicates_justseen(
    all_reachable(i) for i in count(1)
))) # type: ignore
