from game.components.transform import TransformComponent
from utils import WIDTH, HEIGHT

class Camera:
    def __init__(self, target: TransformComponent | None = None):
        self.target = target
        self.x = 0.0
        self.y = 0.0
        self.update()

    def apply(self, transform) -> tuple[float, float]:
        return transform.x - self.x, transform.y - self.y

    def update(self) -> None:
        if self.target:
            self.x = self.target.get_center()[0] - WIDTH // 2
            self.y = self.target.get_center()[1] - HEIGHT // 2
        else:
            self.x = 0.0
            self.y = 0.0