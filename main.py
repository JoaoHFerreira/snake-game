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

    snake = Snake(length=LENGTH, height=HEIGHT)
    game_control = GameControl(snake)
    grid = Grid(length=LENGTH, height=HEIGHT)

    while True:
        game_control.run_step()
        grid.show_grid(
            game_control.snake.body,
            game_control.food_position,
            game_control.score,
        )

        if game_control.game_over:
            grid.game_over()
            break
        time.sleep(0.1)
