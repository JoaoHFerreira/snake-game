from collections import namedtuple
from enum import Enum


class Command(str, Enum):
    RIGHT = "d"
    LEFT = "a"
    UP = "w"
    DOWN = "s"


FoodPosition = namedtuple("food_position", "x y")
HeadCoordinates = namedtuple("head_coordinates", "x y")
