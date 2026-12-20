import pygame
import random
from settings import MWidth, MHeight
from core.combat import calc_damage


class Spitter:
    def __init__(self, x=None, y=None, hp_mult=1.0, dmg_mult=1.0):
        if x is None:
            x = random.randint(100, MWidth - 100)
        if y is None:
            y = random.randint(100, MHeight - 100)
        self.x = x
        self.y = y
        self.size = 18
        self.speed = 55
        self.max_hp = int(70 * hp_mult)
        self.hp = self.max_hp
        self.dmg = int(15 * dmg_mult)
        self.alive = True
        self.attack_range = 220
        self.cd = 0
        self.attack_cooldown = 2.0
        self.armor = 1
        self.pierce = 2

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
            if self.cd <= 0 and world is not None:
                from game_objects.obstackles.bulet import Bullet
                world.bullets.append(Bullet(self.x, self.y, nearest,
                                            dmg=self.dmg, pierce=self.pierce))
                self.cd = self.attack_cooldown

    def draw(self, screen, camera):
        r = camera.apply(self.get_rect())
        pygame.draw.ellipse(screen, (80, 150, 60), r)
        pygame.draw.ellipse(screen, (40, 80, 30), r, 2)
        pygame.draw.circle(screen, (150, 220, 100),
                           (r.centerx, r.centery + 3), 4)
        pygame.draw.rect(screen, (200, 0, 0), (r.x, r.y - 5, r.width, 3))
        pygame.draw.rect(screen, (0, 200, 0),
                         (r.x, r.y - 5, int(r.width * self.hp / self.max_hp), 3))