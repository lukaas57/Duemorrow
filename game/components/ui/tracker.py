from pygame import Surface

from game.components.sprite import SpriteComponent
from game.components.stats import Value
from game.components.transform import TransformComponent
from game.components.ui.text import TextComponent
from utils import TILE_SIZE


class ValueTrackerComponent:

    def __init__(self, x: int, y: int, value: Value, image_path: str, size=24, spacing=8):
        self.value = value

        self.transform = TransformComponent(x, y, width=TILE_SIZE//2, height=TILE_SIZE//2)
        self.sprite = SpriteComponent(self.transform, image_path=image_path)

        text_x = self.transform.x + self.transform.width + spacing
        text_y = self.transform.get_center()[1] - (size // 2)

        self.text = TextComponent(text_x, text_y, str(self.value.value), size=size)

    def update(self) -> None:
        self.text.set_text(str(self.value.value))

    def draw(self, screen: Surface) -> None:
        self.sprite.draw(screen)
        self.text.draw(screen)
