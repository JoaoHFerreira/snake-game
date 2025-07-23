from collections import namedtuple
from enum import Enum


class GridChars(str, Enum):
    SNAKE_BODY = "o"
    FOOD = "*"
    BAR = "|"
    LINE = "-"
    BREAK_LINE = "\n"
    SCORE = "SCORE: "
    SPACE = " "
    GAME_OVER = "GAME OVER"


class Command(str, Enum):
    RIGHT = "d"
    LEFT = "a"
    UP = "w"
    DOWN = "s"


FoodPosition = namedtuple("food_position", "x y")
HeadCoordinates = namedtuple("head_coordinates", "x y")
