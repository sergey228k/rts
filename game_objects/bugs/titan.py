import pygame
import random
from settings import MWidth, MHeight
from core.combat import calc_damage


class Titan:
    def __init__(self, x=None, y=None, hp_mult=1.0, dmg_mult=1.0):
        if x is None:
            x = random.randint(100, MWidth - 100)
        if y is None:
            y = random.randint(100, MHeight - 100)
        self.x = x
        self.y = y
        self.size = 60
        self.speed = 25
        self.max_hp = int(3000 * hp_mult)
        self.hp = self.max_hp
        self.dmg = int(60 * dmg_mult)
        self.alive = True
        self.attack_range = 70
        self.cd = 0
        self.attack_cooldown = 2.5
        self.armor = 6
        self.pierce = 5

    def get_rect(self):
        return pygame.Rect(self.x - self.size // 2,
                           self.y - self.size // 2,
                           self.size, self.size)

    def take_damage(self, dmg):
        self.hp -= dmg
        if self.hp <= 0:
            self.hp = 0
            self.alive = False

    def update(self, dt, targets, hq=None, world=None):
        if self.cd > 0:
            self.cd -= dt
        nearest = None
        best = 1e9
        for t in targets:
            if not t.alive:
                continue
            d = ((self.x - t.x) ** 2 + (self.y - t.y) ** 2) ** 0.5
            if d < best:
                best = d
                nearest = t
        if nearest is None:
            return
        if best > self.attack_range:
            dx = nearest.x - self.x
            dy = nearest.y - self.y
            dist = (dx * dx + dy * dy) ** 0.5
            self.x += dx / dist * self.speed * dt
            self.y += dy / dist * self.speed * dt
        else:
            if self.cd <= 0:
                armor = getattr(nearest, "armor", 0)
                dmg = calc_damage(self.dmg, self.pierce, armor)
                nearest.take_damage(dmg)
                self.cd = self.attack_cooldown

    def draw(self, screen, camera):
        r = camera.apply(self.get_rect())
        pygame.draw.ellipse(screen, (80, 40, 40), r)
        pygame.draw.ellipse(screen, (40, 15, 15), r, 5)
        for i in range(3):
            cx = r.x + r.width * (i + 1) // 4
            pygame.draw.line(screen, (200, 180, 60),
                             (cx, r.top + 6), (cx, r.top + 20), 2)
        pygame.draw.rect(screen, (200, 0, 0), (r.x, r.y - 12, r.width, 6))
        pygame.draw.rect(screen, (0, 200, 0),
                         (r.x, r.y - 12, int(r.width * self.hp / self.max_hp), 6))