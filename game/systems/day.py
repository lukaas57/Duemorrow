import pygame
from pygame import Vector2

from game.components.ui.button import Button
from game.components.ui.text import TextComponent
from utils import COLORS, TILE_SIZE, PIXEL_SIZE


class DaySummary:
    def __init__(self, player, restart_button):
        self.player = player
        self.shop = None
        self.restart_button = restart_button

        self.last_screen_size = (0, 0)

        self.next_day_button = Button(0, 0, width=TILE_SIZE * 2, height=TILE_SIZE * 0.7, center=True, text="Next")
        self.shop_button = Button(0, 0, width=TILE_SIZE * 2, height=TILE_SIZE * 0.7, center=True, text="Shop", color=COLORS[0])

        self.end_day_button = Button(0, 0, height=TILE_SIZE * 0.7, width=TILE_SIZE * 3, text="End day", center=True)
        self.end_day_button.set_on_click(self.end_early)

        self.can_end_early = False
        self.ended_early = False

        self.day = 1
        self.upgrade_count = 0
        self.coins_earned = 0
        self.xp_gained = 0
        self.enemies_killed = 0

        self.summary_text = TextComponent(0, 0, "")
        self.xp_text = TextComponent(0, 0, "")
        self.upgrade_text = TextComponent(0, 0, "")
        self.enemies_killed_text = TextComponent(0, 0, "")
        self.cost_text = TextComponent(0, 0, "")

        self.succeeded_text = TextComponent(0, 0, "Day succeeded!", size=30, color=COLORS[8])
        self.failed_text = TextComponent(0, 0, "Day failed!", size=30, color=COLORS[14])

        self.dark_overlay = pygame.Surface((0, 0))
        self.dark_overlay.set_alpha(160)
        self.dark_overlay.fill((0, 0, 0))

        self.daily_fee = 50

        self.failed = True
        self.active = False

    def rebuild_layout(self, sw, sh):
        self.last_screen_size = (sw, sh)

        button = self.restart_button
        button.transform.position = Vector2(sw // 2 - button.transform.width // 2, sh * 0.7 - button.transform.height // 2)

        self.dark_overlay = pygame.Surface(self.last_screen_size)
        self.dark_overlay.set_alpha(160)
        self.dark_overlay.fill((0, 0, 0))

        self.next_day_button.update_position(sw * 0.6, sh * 0.7)
        self.shop_button.update_position(sw * 0.4, sh * 0.7)
        self.end_day_button.update_position(sw * 0.5, sh - TILE_SIZE // 2)

        self.summary_text.x, self.summary_text.y = sw//2 - 576//2, sh//2 - (5 * (30 + PIXEL_SIZE*3)//2)

        title_x = sw // 2
        title_y = sh * 0.25
        self.succeeded_text.x, self.succeeded_text.y = title_x, title_y
        self.failed_text.x, self.failed_text.y = title_x, title_y

    def end_early(self):
        self.ended_early = True

    def next_day(self):
        self.active = False
        self.day += 1
        self.upgrade_count = 0
        self.coins_earned = 0
        self.xp_gained = 0
        self.enemies_killed = 0
        self.daily_fee = int(self.daily_fee * 2)

    def handle_event(self, event):
        if self.can_end_early:
            self.end_day_button.handle_event(event)

        if self.active:
            if self.failed:
                self.restart_button.handle_event(event)
                return

            self.next_day_button.handle_event(event)
            self.shop_button.handle_event(event)

    def update(self, time, mouse_pos):
        if self.player.stats.coins.value >= self.daily_fee and not self.active:
            self.can_end_early = True
            self.end_day_button.update(mouse_pos)
        else:
            self.can_end_early = False

        if (time >= 60 * 5 and not self.active) or self.ended_early:
            self.active = True
            self.ended_early = False

            if self.player.stats.coins.value >= self.daily_fee:
                self.failed = False
            else:
                self.failed = True

            self.player.stats.coins.value -= self.daily_fee

        if self.active:
            self.summary_text.set_text(
                f"Coins earned:         +{self.coins_earned}\n"
                f"XP gained:            +{self.xp_gained}\n"
                f"Upgrades acquired:    +{self.upgrade_count}\n"
                f"Enemies killed:        {self.enemies_killed}\n"
                f"Daily fee:            -{self.daily_fee}"
            )


            if self.failed:
                self.cost_text.set_color(COLORS[14])
                self.restart_button.update(mouse_pos)
                return

            self.cost_text.set_color(COLORS[4])
            self.next_day_button.update(mouse_pos)
            # self.shop_button.update(mouse_pos)

    def draw(self, screen, camera):
        if screen.get_size() != self.last_screen_size:
            self.rebuild_layout(screen.get_width(), screen.get_height())

        if self.can_end_early:
            self.end_day_button.draw(screen, camera, shadow=True)

        if not self.active:
            return

        screen.blit(self.dark_overlay, (0, 0))
        self.summary_text.draw(screen, camera, shadow=True, offset=PIXEL_SIZE * 4)

        if self.failed:
            self.failed_text.draw(screen, camera, center=True, shadow=True)
            self.restart_button.draw(screen, camera, shadow=True)
            return

        self.succeeded_text.draw(screen, camera, center=True, shadow=True)
        self.next_day_button.draw(screen, camera, shadow=True)
        self.shop_button.draw(screen, camera, shadow=True)