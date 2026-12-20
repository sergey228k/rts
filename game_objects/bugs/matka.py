import pygame
import random
from settings import MWidth, MHeight
from core.combat import calc_damage


class Matka:
    def __init__(self, x=None, y=None, hp_mult=1.0, dmg_mult=1.0):
        if x is None:
            x = random.randint(100, MWidth - 100)
        if y is None:
            y = random.randint(100, MHeight - 100)
        self.x = x
        self.y = y
        self.size = 50
        self.speed = 30
        self.max_hp = int(1500 * hp_mult)
        self.hp = self.max_hp
        self.dmg = int(40 * dmg_mult)
        self.alive = True
        self.attack_range = 60
        self.cd = 0
        self.attack_cooldown = 2.0
        self.armor = 5
        self.pierce = 4
        self.spawn_cd = 5.0
        self.spawn_interval = 5.0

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
        self.spawn_cd -= dt
        if self.spawn_cd <= 0 and world is not None:
            self.spawn_cd = self.spawn_interval
            from game_objects.bugs.mini import Mini
            for _ in range(3):
                m = Mini(x=self.x + random.uniform(-40, 40),
                         y=self.y + random.uniform(-40, 40),
                         hp_mult=world.wave_mgr.hp_mult,
                         dmg_mult=world.wave_mgr.dmg_mult)
                world.bugs.append(m)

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
        pygame.draw.ellipse(screen, (180, 40, 100), r)
        pygame.draw.ellipse(screen, (90, 20, 50), r, 4)
        pygame.draw.circle(screen, (255, 220, 100),
                           (r.centerx - 10, r.centery - 4), 4)
        pygame.draw.circle(screen, (255, 220, 100),
                           (r.centerx + 10, r.centery - 4), 4)
        pygame.draw.rect(screen, (200, 0, 0), (r.x, r.y - 10, r.width, 5))
        pygame.draw.rect(screen, (0, 200, 0),
                         (r.x, r.y - 10, int(r.width * self.hp / self.max_hp), 5))