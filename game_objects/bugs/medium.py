import pygame
import random
from settings import MWidth, MHeight
from core.combat import calc_damage


class MediumBug:
    def __init__(self, x=None, y=None, hp_mult=1.0, dmg_mult=1.0):
        if x is None:
            x = random.randint(100, MWidth - 100)
        if y is None:
            y = random.randint(100, MHeight - 100)
        self.x = x
        self.y = y
        self.size = 22
        self.speed = 45
        self.max_hp = int(80 * hp_mult)
        self.hp = self.max_hp
        self.dmg = int(15 * dmg_mult)
        self.alive = True
        self.target = self._random_target()
        self.attack_range = 40
        self.cd = 0
        self.attack_cooldown = 1.2
        self.armor = 2
        self.pierce = 1

    def _random_target(self):
        return (random.randint(100, MWidth - 100),
                random.randint(100, MHeight - 100))

    def get_rect(self):
        return pygame.Rect(self.x - self.size // 2,
                           self.y - self.size // 2,
                           self.size, self.size)

    def take_damage(self, dmg):
        self.hp -= dmg
        if self.hp <= 0:
            self.hp = 0
            self.alive = False

    def update(self, dt, targets):
        if self.cd > 0:
            self.cd -= dt
        nearest = None
        best = 1e9
        for t in targets:
            if not t.alive:
                continue
            d = self._dist(t)
            if d < best:
                best = d
                nearest = t
        if nearest is None:
            self._wander(dt)
            return
        if best > self.attack_range:
            dx, dy = nearest.x - self.x, nearest.y - self.y
            dist = (dx * dx + dy * dy) ** 0.5
            self.x += dx / dist * self.speed * dt
            self.y += dy / dist * self.speed * dt
        else:
            if self.cd <= 0:
                armor = getattr(nearest, "armor", 0)
                dmg = calc_damage(self.dmg, self.pierce, armor)
                nearest.take_damage(dmg)
                self.cd = self.attack_cooldown

    def _wander(self, dt):
        tx, ty = self.target
        dx, dy = tx - self.x, ty - self.y
        dist = (dx * dx + dy * dy) ** 0.5
        if dist < 5:
            self.target = self._random_target()
            return
        self.x += dx / dist * self.speed * dt
        self.y += dy / dist * self.speed * dt

    def _dist(self, other):
        dx = self.x - other.x
        dy = self.y - other.y
        return (dx * dx + dy * dy) ** 0.5

    def draw(self, screen, camera):
        r = camera.apply(self.get_rect())
        pygame.draw.ellipse(screen, (120, 40, 40), r)
        pygame.draw.ellipse(screen, (60, 15, 15), r, 3)
        pygame.draw.rect(screen, (200, 0, 0), (r.x, r.y - 6, r.width, 3))
        pygame.draw.rect(screen, (0, 200, 0),
                         (r.x, r.y - 6, int(r.width * self.hp / self.max_hp), 3))