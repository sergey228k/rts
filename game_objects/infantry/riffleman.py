import pygame
from game_objects.obstackles.bulet import Bullet


class Rifleman:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 16
        self.hp = 100
        self.max_hp = 100
        self.alive = True
        self.speed = 100
        self.attack_range = 220
        self.cd = 0
        self.attack_cooldown = 0.8
        self.target = None
        self.selected = False
        self.armor = 1
        self.pierce = 1

    def get_rect(self):
        return pygame.Rect(self.x - self.size // 2,
                           self.y - self.size // 2,
                           self.size, self.size)

    def take_damage(self, dmg):
        self.hp -= dmg
        if self.hp <= 0:
            self.hp = 0
            self.alive = False

    def order_move(self, x, y):
        self.target = (x, y)

    def order_gather(self, iron):
        pass

    def handle_click(self, world, mx, my, button):
        if button == 1:
            if self.get_rect().collidepoint(mx, my):
                self.selected = True
                return True
            return False
        if button == 3 and self.selected:
            self.order_move(mx, my)
            return True
        return False

    def update(self, dt, bugs, bullets, world=None):
        if self.cd > 0:
            self.cd -= dt
        if self.target is not None:
            tx, ty = self.target
            dx, dy = tx - self.x, ty - self.y
            dist = (dx * dx + dy * dy) ** 0.5
            if dist < 4:
                self.target = None
            else:
                self.x += dx / dist * self.speed * dt
                self.y += dy / dist * self.speed * dt

        nearest = None
        best = 1e9
        for b in bugs:
            if not b.alive:
                continue
            d = ((self.x - b.x) ** 2 + (self.y - b.y) ** 2) ** 0.5
            if d < best and d <= self.attack_range:
                best = d
                nearest = b

        if nearest and self.cd <= 0:
            if world is not None and not world.supplies.can_shoot(self):
                return
            if world is not None:
                world.supplies.consume(self)
            dmg = 20
            if world is not None:
                dmg *= world.dmg_bonus
            bullets.append(Bullet(self.x, self.y, nearest,
                                  dmg=dmg, pierce=self.pierce))
            self.cd = self.attack_cooldown

    def draw(self, screen, camera):
        r = camera.apply(self.get_rect())
        pygame.draw.rect(screen, (240, 200, 60), r)
        pygame.draw.rect(screen, (120, 100, 20), r, 2)
        pygame.draw.line(screen, (40, 40, 40),
                         (r.right, r.centery),
                         (r.right + 8, r.centery), 2)
        pygame.draw.rect(screen, (200, 0, 0), (r.x, r.y - 5, r.width, 3))
        pygame.draw.rect(screen, (0, 200, 0),
                         (r.x, r.y - 5, int(r.width * self.hp / self.max_hp), 3))
        if self.selected:
            pygame.draw.rect(screen, (255, 255, 0),
                             (r.x - 3, r.y - 3, r.width + 6, r.height + 6), 1)