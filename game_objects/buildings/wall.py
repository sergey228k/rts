import pygame


class Wall:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 40
        self.hp = 400
        self.max_hp = 400
        self.alive = True
        self.armor = 5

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
        pygame.draw.rect(screen, (130, 130, 140), r)
        pygame.draw.rect(screen, (70, 70, 80), r, 3)
        for i in range(1, 4):
            y = r.y + i * (r.height // 4)
            pygame.draw.line(screen, (70, 70, 80), (r.x, y), (r.right, y), 1)
        pygame.draw.rect(screen, (200, 0, 0), (r.x, r.y - 6, r.width, 3))
        pygame.draw.rect(screen, (0, 200, 0),
                         (r.x, r.y - 6, int(r.width * self.hp / self.max_hp), 3))