import time
from lib.grid import Grid
from lib.snake import Snake
from lib.game_control import GameControl

import sys
import tty

LENGTH = 55
HEIGHT = 11


if __name__ == "__main__":
    tty.setcbreak(sys.stdin.fileno())

    snake = Snake()
    game_control = GameControl(length=LENGTH, height=HEIGHT)
    grid = Grid(length=LENGTH,  height=HEIGHT)
    while True:
        game_control.run_step()
        # from IPython import embed
        # embed()
        # snake.add_path(game_control.x, game_control.y)
        grid.show_grid(game_control.head_coordinates, game_control.food_position, game_control.score)
        time.sleep(0.1)
