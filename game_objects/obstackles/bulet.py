class Bullet:
    def __init__(self, x, y, target, dmg=20, pierce=1):
        self.x = x
        self.y = y
        self.target = target
        self.speed = 500
        self.life = 1.5
        self.alive = True
        self.damage = dmg
        self.pierce = pierce