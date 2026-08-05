from game.components.ui.button import Button
from game.components.ui.text import TextComponent
from utils import COLORS, WIDTH, HEIGHT, TILE_SIZE


class DaySummary:
    def __init__(self, player, restart_button):
        self.player = player
        self.shop = None

        self.next_day_button = Button(WIDTH*0.6, HEIGHT * 0.7, width=TILE_SIZE*2, center=True)
        self.shop_button = Button(WIDTH*0.4, HEIGHT * 0.7, width=TILE_SIZE*2, center=True)
        self.restart_button = restart_button

        self.day = 1
        self.upgrade_count = 0
        self.coins_earned = 0
        self.xp_gained = 0
        self.total_score = 0

        self.succeeded_text = TextComponent(WIDTH//2, HEIGHT*0.25, "Day succeeded!", size=30, color=COLORS[8])
        self.failed_text = TextComponent(WIDTH//2, HEIGHT*0.25, "Day failed!", size=30, color=COLORS[14])

        self.min_day_cost = 50

        self.failed = True
        self.active = False

    def next_day(self):
        self.day += 1
        self.upgrade_count = 0
        self.coins_earned = 0
        self.xp_gained = 0

        self.player.stats.coins.value -= self.min_day_cost

        self.min_day_cost = int(self.min_day_cost * 1.5)


    def handle_event(self, event):
        if self.active:

            if self.failed:
                self.restart_button.handle_event(event)
                return

            self.next_day_button.handle_event(event)
            self.shop_button.handle_event(event)

    def update(self, time, mouse_pos):
        if time >= 60 * 5 and not self.active:
            self.active  = True
            if self.player.stats.coins.value >= self.min_day_cost:
                self.failed = False
            else:
                self.failed = True

        elif time < 60 * 5 and self.active:
            self.active = False

        if self.active:

            if self.failed:
                self.restart_button.update(mouse_pos)
                return

            self.next_day_button.update(mouse_pos)
            self.shop_button.update(mouse_pos)

    def draw(self, screen, camera):
        if not self.active:
            return

        if self.failed:
            self.failed_text.draw(screen, camera, center=True, shadow=True)
            self.restart_button.draw(screen)
            return

        self.succeeded_text.draw(screen, camera, center=True, shadow=True)

        self.next_day_button.draw(screen)
        self.shop_button.draw(screen)


    #TODO: add skip day mechanics if enough gold


    # xp earned
    # coins earned
    # upgrades gained
    # monsters killed
