from game.game import Game
from game.overlays.main_menu import MainMenu


def main_dev():
    game = Game("jano", True)
    game.run()

if __name__ == "__main__":
    main_dev()