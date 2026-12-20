import pygame
import random
from settings import MWidth, MHeight
from core.combat import calc_damage


class Coward:
    def __init__(self, x=None, y=None, hp_mult=1.0, dmg_mult=1.0):
        if x is None:
            x = random.randint(100, MWidth - 100)
        if y is None:
            y = random.randint(100, MHeight - 100)
        self.x = x
        self.y = y
        self.size = 16
        self.speed = 70
        self.max_hp = int(50 * hp_mult)
        self.hp = self.max_hp
        self.dmg = int(10 * dmg_mult)
        self.alive = True
        self.attack_range = 30
        self.cd = 0
        self.attack_cooldown = 1.0
        self.armor = 1
        self.pierce = 0

    def get_rect(self):
        return pygame.Rect(self.x - self.size // 2,
                           self.y - self.size // 2,
                           self.size, self.size)

    def take_damage(self, dmg):
        self.hp -= dmg
        if self.hp <= 0:
            self.hp = 0
            self.alive = False

    def update(self, dt, targets, hq=None):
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

        fleeing = self.hp < self.max_hp * 0.3
        if fleeing:
            dx = self.x - nearest.x
            dy = self.y - nearest.y
            dist = (dx * dx + dy * dy) ** 0.5
            if dist < 1:
                dist = 1
            self.x += dx / dist * self.speed * 1.5 * dt
            self.y += dy / dist * self.speed * 1.5 * dt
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
        pygame.draw.ellipse(screen, (140, 180, 60), r)
        pygame.draw.ellipse(screen, (70, 90, 30), r, 2)
        pygame.draw.rect(screen, (200, 0, 0), (r.x, r.y - 5, r.width, 3))
        pygame.draw.rect(screen, (0, 200, 0),
                         (r.x, r.y - 5, int(r.width * self.hp / self.max_hp), 3))