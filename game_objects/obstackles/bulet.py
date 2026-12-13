class Bullet:
    def __init__(self, x, y, target):
        self.x = x
        self.y = y
        self.target = target
        self.speed = 500
        self.life = 1.5
        self.alive = True
        self.damage = 20