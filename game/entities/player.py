import entity

class Player(entity.Entity):

    def __init__(self, x, y, nickname):
        super().__init__(x,y)

        self.nickname = nickname
        self.inventory = []


    def get_items(self):
        inv = []
        self.inventory = inv

    # TODO: need to overwrite entity draw to draw nickname as well
    def draw(self):
        pass