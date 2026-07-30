from pygame import Vector2

from game.components.stats import StatsComponent
from game.components.ui.button import Button
from utils import TILE_SIZE, WIDTH, HEIGHT


def add_stat(value, stat):
    stat.value += value

def load_upgrades():
    upgrades = []
    return upgrades

def add_buttons(on_click):
    one_width = 3 * TILE_SIZE
    one_height = 5 * TILE_SIZE
    offset = one_width + TILE_SIZE
    width = 3 * one_width + 2 * TILE_SIZE
    screen_center_x = WIDTH // 2
    screen_center_y = HEIGHT // 2
    draw_pos_x = screen_center_x - width // 2
    draw_pos_y = screen_center_y - one_height // 2

    buttons = []
    for i in range(3):
        buttons.append(Button(draw_pos_x + offset * i, draw_pos_y, one_width, one_height, on_click=on_click))

    return buttons

class UpgradeScreen:

    def __init__(self, stats : StatsComponent):
        self.active = False
        self.stats = stats
        self.upgrades = load_upgrades()
        self.buttons = []

        self.buttons.extend(add_buttons(self.toggle_active))

    def toggle_active(self):
        self.active = not self.active
        self.stats.xp.value = 0

    def handle_event(self, event):
        if self.active:
            for button in self.buttons:
                button.handle_event(event)

    def update(self, mouse_pos):
        if self.stats.xp.value >= 100:
            self.active = True

        if self.active:
            for button in self.buttons:
                button.update(mouse_pos)


    def draw(self, screen, camera=None):
        if self.active:
            for button in self.buttons:
                button.draw(screen)



