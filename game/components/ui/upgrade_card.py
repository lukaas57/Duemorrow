from game.components.sprite import SpriteComponent
from game.components.transform import TransformComponent
from game.components.ui.button import Button, placeholder
from game.components.ui.text import TextComponent
from utils import TILE_SIZE, COLORS, PIXEL_SIZE


class UpgradeCard:
    def  __init__(self, x,y, width=TILE_SIZE*3, height=TILE_SIZE*5, icon="game/assets/textures/placeholder.png", on_click=placeholder):
        self.button = Button(x,y, width=width, height=height, on_click=on_click)
        self.icon_transform = TransformComponent(TILE_SIZE,TILE_SIZE*1.5)
        self.icon = SpriteComponent(self.icon_transform, icon)
        self.name = TextComponent(width//2, TILE_SIZE//2, "Upgrade name",size=10)
        self.description = TextComponent(width//2, TILE_SIZE * 2 + TILE_SIZE*1.5, "Description of the\ncurrent upgrade", size=10, color=COLORS[3])

    def set_icon(self, icon):
        self.icon.set_image(icon)

    def set_description(self, description):
        self.description.set_text(description)

    def set_name(self, name):
        self.name.set_text(name)

    def set_on_click(self, on_click):
        self.button.set_on_click(on_click)

    def handle_event(self, event):
        self.button.handle_event(event)

    def update(self, mouse_pos):
        self.button.update(mouse_pos)

    def draw(self, screen, camera):
        self.button.draw(screen, camera)
        surface = self.button.surface

        self.icon.draw(surface, camera, shadow=True)
        self.name.draw(surface, camera, center=True)
        self.description.draw(surface, camera, center=True)