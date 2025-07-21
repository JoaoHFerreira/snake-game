import time
from lib.grid import Grid
from lib.game_control import GameControl

import sys
import tty

LENGTH = 55
HEIGHT = 11


if __name__ == "__main__":
    tty.setcbreak(sys.stdin.fileno())
    game_control = GameControl(length=LENGTH, height=HEIGHT)
    grid = Grid(length=LENGTH, height=HEIGHT)
    while True:
        game_control.run()
        grid.show_grid(game_control.x, game_control.y)
        time.sleep(0.05)
