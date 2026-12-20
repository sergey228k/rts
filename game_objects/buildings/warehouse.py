import pygame


class Warehouse:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 50
        self.hp = 600
        self.max_hp = 600
        self.alive = True
        self.radius = 180
        self.armor = 3

    def get_rect(self):
        return pygame.Rect(self.x - self.size // 2,
                           self.y - self.size // 2,
                           self.size, self.size)

    def take_damage(self, dmg):
        self.hp -= dmg
        if self.hp <= 0:
            self.hp = 0
            self.alive = False

    def handle_click(self, world, mx, my, button):
        return False

    def update(self, dt, world):
        pass

    def near(self, x, y):
        dx = x - self.x
        dy = y - self.y
        return (dx * dx + dy * dy) <= self.radius * self.radius

    def draw(self, screen, camera):
        r = camera.apply(self.get_rect())
        pygame.draw.rect(screen, (100, 140, 100), r)
        pygame.draw.rect(screen, (50, 80, 50), r, 3)
        pygame.draw.polygon(screen, (70, 110, 70), [
            (r.left, r.top), (r.right, r.top), (r.centerx, r.top - 14),
        ])
        pygame.draw.rect(screen, (200, 0, 0), (r.x, r.y - 8, r.width, 4))
        pygame.draw.rect(screen, (0, 200, 0),
                         (r.x, r.y - 8, int(r.width * self.hp / self.max_hp), 4))