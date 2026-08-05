from game.components.ui.button import Button
from utils import COLORS, WIDTH, HEIGHT, TILE_SIZE


class DaySummary:
    def __init__(self, player):
        self.player = player
        self.shop = None


        self.next_day_button = Button(WIDTH*0.6, HEIGHT * 0.7, width=TILE_SIZE*2, center=True)
        self.shop_button = Button(WIDTH*0.4, HEIGHT * 0.7, width=TILE_SIZE*2, center=True)

        self.day = 0
        self.upgrade_count = 0
        self.coins_earned = 0
        self.xp_gained = 0
        self.total_score = 0

        self.failed = True
        self.active = False

    def next_day(self):
        self.day += 1
        self.upgrade_count = 0
        self.coins_earned = 0
        self.xp_gained = 0

    def handle_event(self, event):
        if self.active:
            self.next_day_button.handle_event(event)
            self.shop_button.handle_event(event)

    def update(self, time, mouse_pos):
        if time >= 60 * 5 and not self.active:
            self.active  = True
        elif time < 60 * 5 and self.active:
            self.active = False

        if self.active:
            self.next_day_button.update(mouse_pos)
            self.shop_button.update(mouse_pos)

    def draw(self, screen, camera):
        if not self.active:
            return

        self.next_day_button.draw(screen)
        self.shop_button.draw(screen)



    # xp earned
    # coins earned
    # upgrades gained
    # monsters killed
