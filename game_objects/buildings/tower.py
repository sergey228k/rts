import pygame
from game_objects.obstackles.bulet import Bullet


class Tower:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 36
        self.hp = 400
        self.max_hp = 400
        self.alive = True
        self.armor = 3
        self.attack_range = 240
        self.cd = 0
        self.attack_cooldown = 1.1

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
        if self.cd > 0:
            self.cd -= dt
        if self.cd > 0:
            return
        nearest = None
        best = 1e9
        for b in world.bugs:
            if not b.alive:
                continue
            d = ((self.x - b.x) ** 2 + (self.y - b.y) ** 2) ** 0.5
            if d < best and d <= self.attack_range:
                best = d
                nearest = b
        if nearest is not None:
            world.bullets.append(Bullet(self.x, self.y, nearest,
                                        dmg=25 * world.dmg_bonus, pierce=2))
            self.cd = self.attack_cooldown

    def draw(self, screen, camera):
        r = camera.apply(self.get_rect())
        pygame.draw.rect(screen, (120, 120, 130), r)
        pygame.draw.rect(screen, (60, 60, 70), r, 3)
        pygame.draw.rect(screen, (90, 90, 100),
                         (r.centerx - 4, r.top - 10, 8, 10))
        pygame.draw.rect(screen, (200, 0, 0), (r.x, r.y - 7, r.width, 3))
        pygame.draw.rect(screen, (0, 200, 0),
                         (r.x, r.y - 7, int(r.width * self.hp / self.max_hp), 3))