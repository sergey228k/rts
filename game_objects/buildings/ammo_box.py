import pygame


class AmmoBox:
    """Ящик с припасами: пустой после установки, поставщики носят сюда патроны."""

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 30
        self.hp = 200
        self.max_hp = 200
        self.alive = True
        self.armor = 1
        self.ammo = 0
        self.max_ammo = 200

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
        pygame.draw.rect(screen, (150, 120, 60), r)
        pygame.draw.rect(screen, (80, 60, 20), r, 2)
        if self.ammo > 0:
            ratio = min(1, self.ammo / self.max_ammo)
            pygame.draw.rect(screen, (200, 180, 60),
                             (r.x + 4, r.bottom - 6,
                              int((r.width - 8) * ratio), 3))
        pygame.draw.rect(screen, (200, 0, 0), (r.x, r.y - 5, r.width, 3))
        pygame.draw.rect(screen, (0, 200, 0),
                         (r.x, r.y - 5, int(r.width * self.hp / self.max_hp), 3))