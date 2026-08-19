from game.components.ui.button import Button
from game.components.ui.text import TextComponent
from utils import TILE_SIZE, PIXEL_SIZE


class MainMenu:

    def __init__(self):
        self.title = TextComponent(0,0, "Duemorrow", size=50)

        self.buttons = [
            Button(0,0, height=TILE_SIZE * 0.7, width=TILE_SIZE*4, center=True, text="Play"),
            Button(0,0, height=TILE_SIZE * 0.7, width=TILE_SIZE*4, center=True, text="Settings"),
            Button(0,0, height=TILE_SIZE * 0.7, width=TILE_SIZE*4, center=True, text="Credits"),
            Button(0,0, height=TILE_SIZE * 0.7, width=TILE_SIZE*4, center=True, text="Quit")
        ]

        self.last_screen_size = (0, 0)
        self.active = True

    def rebuild_layout(self, sw, sh):
        self.title.x, self.title.y = sw//2, sw*0.1

        offset = PIXEL_SIZE * 3
        height = len(self.buttons) * self.buttons[0].transform.height + (len(self.buttons)-1) * offset
        screen_center_y = sh//2
        draw_y = screen_center_y - height//2 + self.buttons[0].transform.height//2

        for i, button in enumerate(self.buttons):
            button.update_position(sw//2, draw_y + (i * (offset + button.transform.height)))

    def handle_event(self, event):
        if not self.active:
            return

        for button in self.buttons:
            button.handle_event(event)

    def update(self, mouse_pos):
        if not self.active:
            return

        for button in self.buttons:
            button.update(mouse_pos)

    def draw(self, camera, screen):
        if not self.active:
            return

        if screen.get_size() != self.last_screen_size:
            self.rebuild_layout(screen.get_width(), screen.get_height())

        self.title.draw(screen, camera, center=True, shadow=True)

        for button in self.buttons:
            button.draw(screen, camera, shadow=True)
