from lib.custom_cycle import previous
from lib.enums import Command, FoodPosition

import random
import select
import sys


class GameControl:
    def __init__(self, snake):
        self.snake = snake
        self.score = 0
        self.food_position = FoodPosition(x=0, y=0)
        self.last_pressed = Command.RIGHT
        self.game_over = False

    def run_step(self):
        command = self._get_command()
        self._get_coordinates(command)

        if self._is_snake_colision():
            self.game_over = True

        if self._is_food_colision():
            self.score += 1
            self.snake.feed_body()
            self._generate_food()
        

    def _get_command(self):
        if sys.stdin in select.select([sys.stdin], [], [], 0)[0]:
            return sys.stdin.read(1)
        return self.last_pressed

    def _get_coordinates(self, command):
        match command:
            case Command.RIGHT:
                self.snake.update_coordinates(
                    x=next(self.snake.x_range), y=self.snake.head_coordinates.y
                )
                self.last_pressed = Command.RIGHT
            case Command.LEFT:
                self.snake.update_coordinates(
                    x=previous(self.snake.x_range), y=self.snake.head_coordinates.y
                )
                self.last_pressed = Command.LEFT
            case Command.UP:
                self.snake.update_coordinates(
                    x=self.snake.head_coordinates.x, y=previous(self.snake.y_range)
                )
                self.last_pressed = Command.UP
            case Command.DOWN:
                self.snake.update_coordinates(
                    x=self.snake.head_coordinates.x, y=next(self.snake.y_range)
                )
                self.last_pressed = Command.DOWN
            case _:
                self._run_last_pressed()

    def _run_last_pressed(self):
        return self._get_coordinates(self.last_pressed)

    def _is_food_colision(self):
        return (
            self.food_position.x == self.snake.head_coordinates.x
            and self.food_position.y == self.snake.head_coordinates.y
        )

    def _generate_food(self):
        self.food_position = self._set_food()

        while self._is_food_colision():
            self.food_position = self._set_food()

    def _set_food(self):
        return FoodPosition(
            x=random.choice(self.snake.x_viable_positions),
            y=random.choice(self.snake.y_viable_positions),
        )

    def _is_snake_colision(self):
        return len(self.snake.body) > len(set(self.snake.body))
        