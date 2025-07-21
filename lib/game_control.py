from lib.custom_cycle import cycle, previous

import select
import sys


class GameControl:
    def __init__(self, length, height):
        self.last_pressed = "d"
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
            case "d":
                self.x = next(self.x_range)
                self.last_pressed = "d"
            case "a":
                self.x = previous(self.x_range)
                self.last_pressed = "a"
            case "w":
                self.y = previous(self.y_range)
                self.last_pressed = "w"
            case "s":
                self.y = next(self.y_range)
                self.last_pressed = "s"
            case _:
                self._run_last_pressed()

    def _run_last_pressed(self):
        return self._get_coordinates(self.last_pressed)
