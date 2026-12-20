import pygame


class HQ:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 80
        self.hp = 2000
        self.max_hp = 2000
        self.alive = True
        self.armor = 4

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

    def draw(self, screen, camera):
        r = camera.apply(self.get_rect())
        pygame.draw.rect(screen, (80, 120, 200), r)
        pygame.draw.rect(screen, (40, 60, 120), r, 4)
        pygame.draw.line(screen, (60, 60, 60),
                         (r.centerx, r.top), (r.centerx, r.top - 30), 3)
        pygame.draw.polygon(screen, (220, 60, 60), [
            (r.centerx, r.top - 30),
            (r.centerx + 20, r.top - 22),
            (r.centerx, r.top - 14),
        ])
        pygame.draw.rect(screen, (200, 0, 0), (r.x, r.y - 8, r.width, 5))
        pygame.draw.rect(screen, (0, 200, 0),
                         (r.x, r.y - 8, int(r.width * self.hp / self.max_hp), 5))