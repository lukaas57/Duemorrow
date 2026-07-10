import pygame

class BarComponent:
    def __init__(self, base, maximum, transform, width=100, height=8, color='red'):
        self.base = base
        self.maximum = maximum

        self.transform = transform

        self.width = width
        self.height = height

        self.color = color

        self.ratio = None

    def draw(self, screen):
        self.ratio = self.base.value / self.maximum.value

        x = self.transform.x - self.width//2 + self.transform.width//2
        y = self.transform.y - self.height*3

        pygame.draw.rect(screen, 'gray15', (x, y, self.width, self.height))
        pygame.draw.rect(screen, self.color, (x, y, int(self.ratio*self.width), self.height))