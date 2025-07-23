from lib.custom_cycle import cycle
from lib.enums import HeadCoordinates


class Snake:
    def __init__(self, length, height):
        self.previous_position = None
        self.length = length
        self.height = height
        self.head_coordinates = self._centralize_head(length, height)
        self.body = [self.head_coordinates]
        self.x_range = cycle([value for value in range(length)])
        self.y_range = cycle([value for value in range(height)])
        self.x_viable_positions = [value for value in range(length)]
        self.y_viable_positions = [value for value in range(height)]

    def update_coordinates(self, x, y):
        self.set_previous_position()
        self.set_head_coordinates(x, y)

        if len(self.body) == 1:
            self.body[0] = self.head_coordinates

        elif len(self.body) == 2:
            self.body = [self.head_coordinates, self.previous_position]

        else:
            self.body.pop()
            self.body = [self.head_coordinates] + self.body

    def set_head_coordinates(self, x, y):
        self.head_coordinates = HeadCoordinates(
            x=x,
            y=y,
        )

    def set_previous_position(self):
        self.previous_position = HeadCoordinates(
            x=self.head_coordinates.x,
            y=self.head_coordinates.y,
        )

    def feed_body(self):
        self.body.append(self.previous_position)

    def _centralize_head(self, length, height):
        return HeadCoordinates(x=height // 2, y=length // 2)
