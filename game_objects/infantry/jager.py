import pygame
from game_objects.obstackles.bulet import Bullet


class Jager:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 26
        self.hp = 800
        self.max_hp = 800
        self.alive = True
        self.speed = 60
        self.attack_range = 260
        self.cd = 0
        self.attack_cooldown = 1.0
        self.target = None
        self.selected = False
        self.armor = 5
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
            dmg = 70
            if world is not None:
                dmg *= world.dmg_bonus
            bullets.append(Bullet(self.x, self.y, nearest,
                                  dmg=dmg, pierce=self.pierce))
            self.cd = self.attack_cooldown

    def draw(self, screen, camera):
        r = camera.apply(self.get_rect())
        pygame.draw.rect(screen, (200, 60, 60), r)
        pygame.draw.rect(screen, (100, 20, 20), r, 3)
        pygame.draw.rect(screen, (255, 180, 60),
                         (r.x + 4, r.y + 4, r.width - 8, r.height - 8), 2)
        pygame.draw.line(screen, (30, 30, 30),
                         (r.right, r.centery),
                         (r.right + 14, r.centery), 4)
        pygame.draw.rect(screen, (200, 0, 0), (r.x, r.y - 6, r.width, 3))
        pygame.draw.rect(screen, (0, 200, 0),
                         (r.x, r.y - 6, int(r.width * self.hp / self.max_hp), 3))
        if self.selected:
            pygame.draw.rect(screen, (255, 255, 0),
                             (r.x - 3, r.y - 3, r.width + 6, r.height + 6), 1)