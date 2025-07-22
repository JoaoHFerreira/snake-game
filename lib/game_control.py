from lib.custom_cycle import cycle, previous

from collections import namedtuple
from enum import Enum
import random
import select
import sys


class Command(str, Enum):
    RIGHT = "d"
    LEFT = "a"
    UP = "w"
    DOWN = "s"


FoodPostion = namedtuple("food_position", "x y")
HeadCoordinates = namedtuple("head_coordinates", "x y")


class GameControl:
    def __init__(self, length, height):
        self.score = 0
        self.length = length
        self.height = height
        self.food_position = FoodPostion(x=0, y=0)
        self.last_pressed = Command.RIGHT
        self.head_coordinates = self._centralize_axis(length, height)
        self.x_range = cycle([value for value in range(length)])
        self.y_range = cycle([value for value in range(height)])

    def run_step(self):
        command = self._get_command()
        self._get_coordinates(command)

        if self._is_colision():
            self.score += 1
            self._generate_food()

    def _centralize_axis(self, length, height):
        return HeadCoordinates(x=height // 2, y=length // 2)

    def _get_command(self):
        if sys.stdin in select.select([sys.stdin], [], [], 0)[0]:
            return sys.stdin.read(1)
        return self.last_pressed

    def _get_coordinates(self, command):
        match command:
            case Command.RIGHT:
                self.head_coordinates = HeadCoordinates(
                    x=next(self.x_range), y=self.head_coordinates.y
                )
                self.last_pressed = Command.RIGHT
            case Command.LEFT:
                self.head_coordinates = HeadCoordinates(
                    x=previous(self.x_range), y=self.head_coordinates.y
                )
                self.last_pressed = Command.LEFT
            case Command.UP:
                self.head_coordinates = HeadCoordinates(
                    x=self.head_coordinates.x, y=previous(self.y_range)
                )
                self.last_pressed = Command.UP
            case Command.DOWN:
                self.head_coordinates = HeadCoordinates(
                    x=self.head_coordinates.x, y=next(self.y_range)
                )
                self.last_pressed = Command.DOWN
            case _:
                self._run_last_pressed()

    def _run_last_pressed(self):
        return self._get_coordinates(self.last_pressed)


    def _is_colision(self):
        return self.food_position.x == self.head_coordinates.x and self.food_position.y == self.head_coordinates.y

    def _generate_food(self):
        self.food_position = FoodPostion(
            x=random.choice([value for value in range(1, self.length - 1)]),
            y=random.choice([value for value in range(1, self.height - 1)]),
        )

        while self._is_colision():
            self.food_position = FoodPostion(
                x=random.choice([value for value in range(1, self.length - 1)]),
                y=random.choice([value for value in range(1, self.height - 1)]),
            )
