import pygame
import random
from settings import MWidth, MHeight
from core.combat import calc_damage


class Guard:
    def __init__(self, x, y, home_hive=None, hp_mult=1.0, dmg_mult=1.0):
        self.x = x
        self.y = y
        self.home_hive = home_hive
        self.size = 22
        self.speed = 50
        self.max_hp = int(150 * hp_mult)
        self.hp = self.max_hp
        self.dmg = int(20 * dmg_mult)
        self.alive = True
        self.attack_range = 200
        self.cd = 0
        self.attack_cooldown = 1.8
        self.armor = 3
        self.pierce = 2
        self.guard_radius = 250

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

        if self.home_hive is not None and self.home_hive.alive:
            dist_home = ((self.x - self.home_hive.x) ** 2
                         + (self.y - self.home_hive.y) ** 2) ** 0.5
            if dist_home > self.guard_radius:
                dx = self.home_hive.x - self.x
                dy = self.home_hive.y - self.y
                dist = (dx * dx + dy * dy) ** 0.5
                self.x += dx / dist * self.speed * dt
                self.y += dy / dist * self.speed * dt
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
        pygame.draw.rect(screen, (120, 60, 140), r)
        pygame.draw.rect(screen, (60, 20, 70), r, 3)
        pygame.draw.circle(screen, (200, 80, 200),
                           (r.centerx, r.centery), 5)
        pygame.draw.rect(screen, (200, 0, 0), (r.x, r.y - 6, r.width, 3))
        pygame.draw.rect(screen, (0, 200, 0),
                         (r.x, r.y - 6, int(r.width * self.hp / self.max_hp), 3))