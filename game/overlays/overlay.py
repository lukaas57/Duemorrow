import pygame

from game.components.ui.text import TextComponent
from game.components.ui.tracker import StatsTrackerComponent
from game.entities.player import Player
from game.systems.day import DaySummary
from utils import *


class MainOverlay:
    def __init__(self, player: Player, day_summary: DaySummary):
        self.player = player
        self.day_summary = day_summary

        self.upgrade_count_text = TextComponent(20, HEIGHT*0.95, "")
        self.score_text = TextComponent(20, HEIGHT*0.90, "")
        self.time_passed = TextComponent(WIDTH // 2, 32, "")
        self.day = TextComponent(WIDTH//2, 64, "", size=20)
        self.min_day_cost = TextComponent(WIDTH//2, 96, "", size=20)

        self.ui_stats = StatsTrackerComponent(player.stats)


    def update(self, upgrade_count, total_time, needed_xp):
        time = 301 - total_time
        minutes = int(time // 60)
        seconds = int(time % 60)
        self.time_passed.set_text(f"{minutes:02d}:{seconds:02d}")
        self.day.set_text(f"Day {self.day_summary.day}")

        self.min_day_cost.set_text(f"Night cost: {self.day_summary.min_day_cost}")

        self.ui_stats.update(needed_xp)

        self.score_text.set_text(f"Score: {self.player.stats.total_xp.value}")
        self.upgrade_count_text.set_text(f"Upgrades: {upgrade_count}")


    def draw(self, screen, camera):
        self.ui_stats.draw(screen, camera)
        self.score_text.draw(screen, camera, shadow=True)
        self.upgrade_count_text.draw(screen, camera, shadow=True)
        self.time_passed.draw(screen, camera, shadow=True, center=True)
        self.day.draw(screen, camera, shadow=True, center=True)
        self.min_day_cost.draw(screen, camera, shadow=True, center=True)