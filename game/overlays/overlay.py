import pygame

from game.components.ui.text import TextComponent
from game.components.ui.tracker import StatsTrackerComponent
from game.entities.player import Player
from game.systems.day import DaySummary
import utils
from utils import PIXEL_SIZE


class MainOverlay:
    def __init__(self, player: Player, day_summary: DaySummary):
        self.player = player
        self.day_summary = day_summary

        self.last_screen_size = (0, 0)

        self.upgrade_count_text = TextComponent(0, 0, "")
        self.score_text = TextComponent(0, 0, "")
        self.time_passed = TextComponent(0, 0, "")
        self.day = TextComponent(0, 0, "", size=20)
        self.daily_fee = TextComponent(0, 0, "", size=20)

        self.ui_stats = StatsTrackerComponent(player.stats)

    def rebuild_layout(self, sw, sh):
        self.last_screen_size = (sw, sh)

        self.score_text.x = 20
        self.score_text.y = sh * 0.95 - (24 + 2*PIXEL_SIZE)

        self.upgrade_count_text.x = 20
        self.upgrade_count_text.y = sh * 0.95

        center_x = sw // 2
        self.time_passed.x = center_x
        self.time_passed.y = 32

        self.day.x = center_x
        self.day.y = 64

        self.daily_fee.x = center_x
        self.daily_fee.y = 96

    def update(self, upgrade_count, total_time, needed_xp):
        time = 301 - total_time
        minutes = int(time // 60)
        seconds = int(time % 60)

        self.time_passed.set_text(f"{minutes:02d}:{seconds:02d}")
        self.day.set_text(f"Day {self.day_summary.day}")
        self.daily_fee.set_text(f"Daily fee: {self.day_summary.daily_fee}")

        self.ui_stats.update(needed_xp)

        self.score_text.set_text(f"Score: {self.player.stats.total_xp.value}")
        self.upgrade_count_text.set_text(f"Upgrades: {upgrade_count}")

    def draw(self, screen, camera):
        if screen.get_size() != self.last_screen_size:
            self.rebuild_layout(screen.get_width(), screen.get_height())

        self.ui_stats.draw(screen, camera)
        self.score_text.draw(screen, camera, shadow=True)
        self.upgrade_count_text.draw(screen, camera, shadow=True)
        self.time_passed.draw(screen, camera, shadow=True, center=True)
        self.day.draw(screen, camera, shadow=True, center=True)
        self.daily_fee.draw(screen, camera, shadow=True, center=True)