from collections import namedtuple


class Snake:
    def __init__(self):
        self.axis = namedtuple("axis", "x y")
        self.snake_path = []

    def add_path(self, x, y):
        self.snake_path.append(self.axis(x, y))

    def _get_header(self):
        return self.body_list[0]
