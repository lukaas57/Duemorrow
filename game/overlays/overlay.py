import pygame

from game.components.ui.text import TextComponent
from game.components.ui.tracker import StatsTrackerComponent
from game.entities.player import Player
from utils import *


class MainOverlay:
    def __init__(self, player: Player):
        self.player = player

        self.upgrade_count_text = TextComponent(20, HEIGHT*0.95, "")
        self.score_text = TextComponent(20, HEIGHT*0.90, "")
        self.time_passed = TextComponent(WIDTH // 2, 32, "")
        self.ui_stats = StatsTrackerComponent(player.stats)


    def update(self, upgrade_count, total_time, needed_xp):
        time = 301 - total_time

        minutes = int(time // 60)
        seconds = int(time % 60)

        self.ui_stats.update(needed_xp)
        self.score_text.set_text(f"Score: {self.player.stats.total_xp.value}")
        self.upgrade_count_text.set_text(f"Upgrades: {upgrade_count}")

        self.time_passed.set_text(f"{minutes:02d}:{seconds:02d}")


    def draw(self, screen, camera):
        self.ui_stats.draw(screen, camera)
        self.score_text.draw(screen, camera, shadow=True)
        self.upgrade_count_text.draw(screen, camera, shadow=True)
        self.time_passed.draw(screen, camera, shadow=True, center=True)