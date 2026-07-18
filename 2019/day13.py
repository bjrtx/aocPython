import asyncio
from itertools import batched

import numpy as np
from aocd.models import Puzzle
from more_itertools import repeatfunc, iter_suppress

from day05 import run

puzzle = Puzzle(year=2019, day=13)
data = puzzle.input_data
instructions = [int(x) for x in data.split(',')]
instructions[0] = 2
i, o = asyncio.Queue(), asyncio.Queue()

async def runner():
    array = np.zeros((43, 23), dtype=bool)
    score = blocks = deleted = paddle_x = ball_x = 0
    while True:
        await asyncio.sleep(1e-4)
        if not o.empty():
            for (x, y, tile_id) in batched(iter_suppress(repeatfunc(o.get_nowait), asyncio.QueueEmpty), 3):
                if array[x, y]:
                    deleted += 1
                if x == -1 and y == 0:
                    score = tile_id
                else:
                    array[x, y] = tile_id == 2
                    match tile_id:
                        case 2:
                            blocks += 1
                        case 3:
                            paddle_x = x
                        case 4:
                            ball_x = x
                o.task_done()
            if blocks == deleted:
                return blocks, score

            if paddle_x < ball_x:
                joystick = 1
            elif paddle_x > ball_x:
                joystick = -1
            else:
                joystick = 0
            await i.put(joystick)


async def main_loop():
    return (await asyncio.gather(run(instructions, input_=i, output=o), runner()))[1]


puzzle.answer_a, puzzle.answer_b = asyncio.run(main_loop())
