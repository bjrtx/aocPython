import re

from aocd.models import Puzzle

puzzle = Puzzle(year=2020, day=21)
data = puzzle.input_data

d = dict()
all_ingredients = list()
for line in data.splitlines():
    m = re.fullmatch(r"([a-z ]+)\(contains (([a-z]+, )*[a-z]+)\)", line)
    ingredients = m[1].split()
    for allergen in m[2].split(sep=', '):
        d.setdefault(allergen, set(ingredients)).intersection_update(ingredients)
    all_ingredients.extend(ingredients)

potential_allergens = set.union(*d.values())
puzzle.answer_a = sum(x not in potential_allergens for x in all_ingredients)

dangerous_ingredients = dict()
while d:
    for allergen, possible_ingredients in d.items():
        first, *others = possible_ingredients.difference(dangerous_ingredients.values())
        if not others:
            dangerous_ingredients[allergen] = first
            del d[allergen]
            break

puzzle.answer_b = ','.join(ingredient for allergen, ingredient in sorted(dangerous_ingredients.items()))
