from lib.custom_cycle import cycle, previous

from enum import Enum
import select
import sys


class Command(str, Enum):
    RIGHT = "d"
    LEFT = "a"
    UP = "w"
    DOWN = "s"


class GameControl:
    def __init__(self, length, height):
        self.last_pressed = Command.RIGHT
        self.y = height // 2
        self.x = length // 2
        self.x_range = cycle([value for value in range(1, length - 1)])
        self.y_range = cycle([value for value in range(1, height - 1)])

    def run(self):
        command = self._get_command()
        self._get_coordinates(command)

    def _get_command(self):
        if sys.stdin in select.select([sys.stdin], [], [], 0)[0]:
            return sys.stdin.read(1)
        return self.last_pressed

    def _get_coordinates(self, command):
        match command:
            case Command.RIGHT:
                self.x = next(self.x_range)
                self.last_pressed = Command.RIGHT
            case Command.LEFT:
                self.x = previous(self.x_range)
                self.last_pressed = Command.LEFT
            case Command.UP:
                self.y = previous(self.y_range)
                self.last_pressed = Command.UP
            case Command.DOWN:
                self.y = next(self.y_range)
                self.last_pressed = Command.DOWN
            case _:
                self._run_last_pressed()

    def _run_last_pressed(self):
        return self._get_coordinates(self.last_pressed)
