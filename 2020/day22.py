from collections import deque

import more_itertools
from aocd.models import Puzzle

puzzle = Puzzle(year=2020, day=22)
data = puzzle.input_data

deck_1, deck_2 = [
    deque(int(c) for c in stack.splitlines()[1:])
    for stack in data.split('\n\n')]

def combat(player_1 = deck_1, player_2 = deck_2, recursive=False):
    players = deque(player_1), deque(player_2)
    seen = set()
    while all(players):
        signature = tuple(players[0]), tuple(players[1])
        if signature in seen:
            players[1].clear()
        else:
            seen.add(signature)
            cards = [p.popleft() for p in players]
            if recursive and all(c <= len(p) for c, p in zip(cards, players)):
                decks_rec = [deque(more_itertools.take(c, p)) for c, p in zip(cards, players)]
                winner = combat(*decks_rec, recursive=True) <= 0
            else:
                winner = cards[0] <= cards[1]
            players[winner].extend((cards[winner], cards[1 - winner]))

    for p in players:
        p.reverse()
    return sum(i * c for i, c in enumerate(players[0], start=1)) - sum(i * c for i, c in enumerate(players[1], start=1))


puzzle.answer_a, puzzle.answer_b = abs(combat()), abs(combat(recursive=True))
