import sys
from lib.enums import GridChars
from enum import Enum


class Grid:
    def __init__(self, length=55, height=11, snake="."):
        self.length = length
        self.height = height
        self.snake = snake

    def show_grid(self, snake_body, food_position, score):
        sys.stdout.write("\033[H\033[J")
        sys.stdout.flush()

        output = (
            self._get_score(score)
            + GridChars.BREAK_LINE
            + self._get_top_line()
            + GridChars.BREAK_LINE
        )
        for line in self._get_grid_lines(snake_body, food_position):
            output += line + GridChars.BREAK_LINE
        output += self._get_top_line()

        sys.stdout.write(output)
        sys.stdout.flush()

    def game_over(self):
        sys.stdout.write("\033[H\033[J")
        sys.stdout.flush()
        sys.stdout.write(GridChars.GAME_OVER)
        sys.stdout.flush()

    def _get_top_line(self):
        return (self.length + 1) * GridChars.LINE

    def _get_score(self, score):
        return GridChars.SCORE + str(score)

    def _get_grid_lines(self, snake_body, food_position):
        lines = []
        for i in range(self.height):
            line_content = GridChars.BAR.value
            for j in range(self.length):
                if (j, i) in snake_body:
                    line_content += GridChars.SNAKE_BODY
                if (j, i) == food_position:
                    line_content += GridChars.FOOD
                else:
                    line_content += GridChars.SPACE
            line_content += GridChars.BAR.value
            lines.append(line_content)
        return lines
