from game.components.ui.button import Button
from game.components.ui.text import TextComponent
from utils import COLORS, WIDTH, HEIGHT, TILE_SIZE


class DaySummary:
    def __init__(self, player, restart_button):
        self.player = player
        self.shop = None

        self.next_day_button = Button(WIDTH*0.6, HEIGHT * 0.7, width=TILE_SIZE*2, center=True, text="Next")
        self.shop_button = Button(WIDTH*0.4, HEIGHT * 0.7, width=TILE_SIZE*2, center=True, text="Shop", color=COLORS[0])
        self.restart_button = restart_button

        self.day = 1
        self.upgrade_count = 0
        self.coins_earned = 0
        self.xp_gained = 0
        self.enemies_killed = 0
        self.total_score = 0

        self.coins_text = TextComponent(WIDTH*0.25, HEIGHT*0.35, "")
        self.xp_text = TextComponent(WIDTH*0.25, HEIGHT*0.4, "")
        self.upgrade_text = TextComponent(WIDTH*0.25, HEIGHT*0.45, "")
        self.enemies_killed_text = TextComponent(WIDTH*0.25, HEIGHT*0.5, "")
        self.cost_text = TextComponent(WIDTH*0.25, HEIGHT*0.55, "")

        self.succeeded_text = TextComponent(WIDTH//2, HEIGHT*0.25, "Day succeeded!", size=30, color=COLORS[8])
        self.failed_text = TextComponent(WIDTH//2, HEIGHT*0.25, "Day failed!", size=30, color=COLORS[14])

        self.daily_fee = 50

        self.failed = True
        self.active = False

    def next_day(self):
        self.day += 1
        self.upgrade_count = 0
        self.coins_earned = 0
        self.xp_gained = 0

        self.daily_fee = int(self.daily_fee * 1.5)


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
            self.player.stats.coins.value -= self.daily_fee
            print(self.player.stats.coins.value)
            if self.player.stats.coins.value >= self.daily_fee:
                self.failed = False
            else:
                self.failed = True

        elif time < 60 * 5 and self.active:
            self.active = False

        if self.active:

            self.xp_text.set_text(f"XP gained: +{self.xp_gained}")
            self.coins_text.set_text(f"Coins earned: +{self.coins_earned}")
            self.upgrade_text.set_text(f"Upgrades acquired: +{self.upgrade_count}")
            self.enemies_killed_text.set_text(f"Enemies killed: {self.enemies_killed}")
            self.cost_text.set_text(f"Daily fee: -{self.daily_fee}")

            if self.failed:
                self.cost_text.set_color(COLORS[14])
                self.restart_button.update(mouse_pos)
                return

            self.cost_text.set_color(COLORS[4])
            self.next_day_button.update(mouse_pos)
            # self.shop_button.update(mouse_pos)

    def draw(self, screen, camera):
        if not self.active:
            return

        self.xp_text.draw(screen,camera,shadow=True)
        self.coins_text.draw(screen,camera,shadow=True)
        self.upgrade_text.draw(screen,camera,shadow=True)
        self.enemies_killed_text.draw(screen,camera,shadow=True)
        self.cost_text.draw(screen,camera,shadow=True)

        if self.failed:
            self.failed_text.draw(screen, camera, center=True, shadow=True)
            self.restart_button.draw(screen, camera)
            return

        self.succeeded_text.draw(screen, camera, center=True, shadow=True)

        self.next_day_button.draw(screen, camera)
        self.shop_button.draw(screen, camera)


    #TODO: add skip day mechanics if enough gold