import pygame


class HiveCore:
    """Ядро улья — центральный круг. Отсеки не могут его перекрыть."""

    def __init__(self, x, y, radius=35, hp=1500):
        self.x = x
        self.y = y
        self.radius = radius
        self.hp = hp
        self.max_hp = hp
        self.alive = True

    def get_rect(self):
        return pygame.Rect(self.x - self.radius,
                           self.y - self.radius,
                           self.radius * 2, self.radius * 2)

    def take_damage(self, dmg):
        self.hp -= dmg
        if self.hp <= 0:
            self.hp = 0
            self.alive = False

    def overlaps(self, x, y, r):
        dx = x - self.x
        dy = y - self.y
        return (dx * dx + dy * dy) <= (self.radius + r) ** 2

    def draw(self, screen, camera, color=(150, 50, 150), border=(80, 20, 80)):
        r = camera.apply(self.get_rect())
        pygame.draw.ellipse(screen, color, r)
        pygame.draw.ellipse(screen, border, r, 3)