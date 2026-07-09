from utils import TILE_SIZE


class TransformComponent:
    def __init__(self, x, y, width=TILE_SIZE, height=TILE_SIZE, direction="down"):
        self.x = x
        self.y = y

        self.width = width
        self.height = height

        self.direction = direction