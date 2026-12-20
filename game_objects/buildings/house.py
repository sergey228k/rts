import pygame


class House:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 44
        self.hp = 300
        self.max_hp = 300
        self.alive = True
        self.armor = 2
        self.pop_bonus = 5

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
        pygame.draw.rect(screen, (170, 140, 100), r)
        pygame.draw.rect(screen, (90, 70, 50), r, 3)
        pygame.draw.polygon(screen, (140, 60, 40), [
            (r.left, r.top), (r.right, r.top), (r.centerx, r.top - 14),
        ])
        pygame.draw.rect(screen, (200, 0, 0), (r.x, r.y - 7, r.width, 3))
        pygame.draw.rect(screen, (0, 200, 0),
                         (r.x, r.y - 7, int(r.width * self.hp / self.max_hp), 3))