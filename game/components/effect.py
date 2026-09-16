from game.components.sprite import SpriteComponent


class EffectComponent:

    # shield, regen, poison, weakness, slow, swiftness,
    def __init__(self, duration=1, effect="shield"):
        # self.duration = duration
        self.timer = duration
        self.effect = effect


    @property
    def active(self) -> bool:
        return self.timer >= 0


    def update(self, dt):
        if self.timer > 0:
            self.timer -= dt

        print(self.timer)