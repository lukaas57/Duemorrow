from utils import TILE_SIZE


class TransformComponent:
    def __init__(self, x, y, height=TILE_SIZE, width=TILE_SIZE, direction="down"):
        self.x = x
        self.y = y

        self.height = height
        self.width = width

        self.direction = direction