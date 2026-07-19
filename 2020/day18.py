import operator

from aocd.models import Puzzle

puzzle = Puzzle(year=2020, day=18)
data = puzzle.input_data


# Very clever idea by F. Jamitzky (https://code.activestate.com/recipes/384122/)
class Infix:
    def __init__(self, function):
        self.function = function

    def __ror__(self, other):
        return Infix(lambda x, self=self, other=other: self.function(other, x))

    def __or__(self, other):
        return self.function(other)

    def __rlshift__(self, other):
        return Infix(lambda x, self=self, other=other: self.function(other, x))

    def __rshift__(self, other):
        return self.function(other)

    def __call__(self, value1, value2):
        return self.function(value1, value2)


times, plus = Infix(operator.mul), Infix(operator.add)
data_b = data.replace('*', ' |times| ')
data_a = data_b.replace('+', ' |plus| ')

puzzle.answer_a, puzzle.answer_b = (
    sum(eval(line) for line in d.splitlines())
    for d in (data_a, data_b))

