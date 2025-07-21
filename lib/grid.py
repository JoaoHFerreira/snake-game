import sys


class Grid:
    def __init__(self, length=55, height=11, snake="."):
        self.length = length
        self.height = height
        self.snake = snake

    def show_grid(self, x, y):
        sys.stdout.write("\033[H\033[J")
        sys.stdout.flush()

        top = self.length * "-"
        bottom = self.length * "-"
        frame = self._get_grid_lines(x, y)
        output = top + "\n"
        for line in frame:
            output += line + "\n"
        output += bottom

        sys.stdout.write(output)
        sys.stdout.flush()

    def _get_grid_lines(self, x, y, char="."):
        lines = []
        for i in range(self.height):
            line_content = "|"
            for j in range(self.length - 2):
                if i == y and j == x:
                    line_content += char
                else:
                    line_content += " "
            line_content += "|"
            lines.append(line_content)
        return lines
