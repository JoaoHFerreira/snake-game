from enum import Enum
import sys


class Grid:
    def __init__(self, length=55, height=11, snake="."):
        self.length = length
        self.height = height
        self.snake = snake

    def show_grid(self, head_coordinates, food_position, score):
        sys.stdout.write("\033[H\033[J")
        sys.stdout.flush()

        top = (self.length + 1) * "-"
        bottom = (self.length  + 1)* "-"
        socore_view = f"SCORE: {score}"
        frame = self._get_grid_lines(head_coordinates, food_position)

        output = socore_view + "\n"
        output += top + "\n"
        for line in frame:
            output += line + "\n"
        output += bottom

        sys.stdout.write(output)
        sys.stdout.flush()

    def _get_grid_lines(self, head_coordinates, food_position):
        lines = []
        for i in range(self.height):
            line_content = "|"
            for j in range(self.length):
                if i == head_coordinates.y and j == head_coordinates.x:
                    line_content += "o"
                if i == food_position.y and j == food_position.x:
                    line_content += "*"
                else:
                    line_content += " "
            line_content += "|"
            lines.append(line_content)
        return lines
