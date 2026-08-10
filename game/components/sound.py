import pygame

class SoundComponent:
    def __init__(self, sound_path):
        try:
            self.sound = pygame.mixer.Sound(sound_path)
            self.sound.set_volume(0.3)
        except Exception as e:
            print(f"Error loading sound {sound_path}: {e}")
            self.sound = None

    def play(self):
        if self.sound:
            self.sound.play()